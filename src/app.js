import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { readFileSync } from 'node:fs';
import express from 'express';
import * as providers from './providers.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC_DIR = path.join(__dirname, '..', 'public');
const pkg = JSON.parse(readFileSync(path.join(__dirname, '..', 'package.json'), 'utf8'));

/** Builds the Express app. Exported separately from index.js so tests can mount it without a port. */
export function createApp() {
  const app = express();
  app.disable('x-powered-by');

  app.use((req, res, next) => {
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('X-Frame-Options', 'SAMEORIGIN');
    res.setHeader('Referrer-Policy', 'strict-origin-when-cross-origin');
    res.setHeader('Permissions-Policy', 'camera=(), microphone=(), geolocation=()');
    next();
  });

  app.use(express.json({ limit: '32kb' }));

  app.get('/api/health', (req, res) => {
    res.json({ ok: true, name: 'DevClients AI', version: pkg.version, time: new Date().toISOString() });
  });

  app.get('/api/providers', (req, res) => {
    res.json({ providers: providers.PROVIDERS });
  });

  /**
   * Optional server-side connection test. The browser normally calls providers
   * directly, so the key never touches this server. This endpoint exists for
   * local development, automated tests, and hosts that prefer a proxy.
   * It never stores or logs the key.
   */
  app.post('/api/test-connection', async (req, res) => {
    const { providerId, apiKey, model, baseUrl } = req.body || {};
    const provider = providers.getProvider(providerId);
    if (!provider) return res.status(400).json({ ok: false, error: 'Unknown provider' });

    let spec;
    try {
      spec = providers.buildProviderRequest({
        provider: providerId,
        apiKey: typeof apiKey === 'string' ? apiKey : '',
        model: typeof model === 'string' && model ? model : provider.defaultModel,
        baseUrl: typeof baseUrl === 'string' ? baseUrl : undefined,
        messages: [{ role: 'user', content: 'Reply with the single word: OK' }],
        maxTokens: 16,
        stream: false
      });
    } catch (err) {
      return res.status(400).json({ ok: false, error: err.message });
    }

    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 20000);
    try {
      const upstream = await fetch(spec.url, {
        method: 'POST',
        headers: spec.headers,
        body: JSON.stringify(spec.body),
        signal: controller.signal
      });
      const text = await upstream.text();
      clearTimeout(timer);
      if (!upstream.ok) {
        let message = text.slice(0, 400);
        try {
          const j = JSON.parse(text);
          message = (j.error && (j.error.message || j.error)) || message;
        } catch { /* keep raw text */ }
        return res
          .status(upstream.status === 401 || upstream.status === 403 ? 401 : 502)
          .json({ ok: false, status: upstream.status, error: String(message) });
      }
      return res.json({ ok: true, status: upstream.status });
    } catch (err) {
      clearTimeout(timer);
      const aborted = err && err.name === 'AbortError';
      return res
        .status(aborted ? 504 : 502)
        .json({ ok: false, error: aborted ? 'Request timed out after 20s' : 'Could not reach the provider' });
    }
  });

  app.use(express.static(PUBLIC_DIR, { extensions: false, maxAge: process.env.NODE_ENV === 'production' ? '1h' : 0 }));

  // SPA fallback for non-API GET routes.
  app.get(/^\/(?!api\/).*/, (req, res) => {
    res.sendFile(path.join(PUBLIC_DIR, 'index.html'));
  });

  app.use('/api', (req, res) => res.status(404).json({ ok: false, error: 'Not found' }));

  // Central error handler: malformed JSON never produces an HTML stack trace.
  app.use((err, req, res, next) => { // eslint-disable-line no-unused-vars
    const status = err && err.type === 'entity.too.large' ? 413 : 400;
    res.status(status).json({ ok: false, error: status === 413 ? 'Request body too large' : 'Bad request' });
  });

  return app;
}
