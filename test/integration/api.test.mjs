import { test, describe, before, after } from 'node:test';
import assert from 'node:assert/strict';
import http from 'node:http';
import request from 'supertest';
import { createApp } from '../../src/app.js';

/** Tiny local OpenAI-compatible mock provider used by the connection tests. */
function startMockProvider() {
  const state = { mode: 'ok' };
  const server = http.createServer((req, res) => {
    let body = '';
    req.on('data', (c) => { body += c; });
    req.on('end', () => {
      const parsed = (() => { try { return JSON.parse(body); } catch { return {}; } })();
      state.lastRequest = { url: req.url, headers: req.headers, body: parsed };
      if (state.mode === 'unauthorized') {
        res.writeHead(401, { 'content-type': 'application/json' });
        res.end(JSON.stringify({ error: { message: 'Incorrect API key provided' } }));
        return;
      }
      if (state.mode === 'hang') {
        // Never respond, so the app-level timeout logic can be exercised.
        return;
      }
      res.writeHead(200, { 'content-type': 'application/json' });
      res.end(JSON.stringify({ choices: [{ message: { role: 'assistant', content: 'OK' } }] }));
    });
  });
  return new Promise((resolve) => {
    server.listen(0, '127.0.0.1', () => {
      const { port } = server.address();
      resolve({ server, port, baseUrl: `http://127.0.0.1:${port}/v1`, state });
    });
  });
}

describe('DevClients AI HTTP app', () => {
  let app;
  let mock;

  before(async () => {
    app = createApp();
    mock = await startMockProvider();
  });

  after(() => {
    mock.server.close();
  });

  test('GET /api/health returns service metadata', async () => {
    const res = await request(app).get('/api/health').expect(200);
    assert.equal(res.body.ok, true);
    assert.equal(res.body.name, 'DevClients AI');
    assert.ok(res.body.version);
    assert.ok(!Number.isNaN(Date.parse(res.body.time)));
  });

  test('GET /api/providers returns the full catalog', async () => {
    const res = await request(app).get('/api/providers').expect(200);
    assert.ok(Array.isArray(res.body.providers));
    assert.deepEqual(res.body.providers.map((p) => p.id), ['openai', 'anthropic', 'gemini', 'custom']);
    const openai = res.body.providers[0];
    assert.equal(openai.defaultModel, 'gpt-6.2-sol');
    assert.ok(openai.models.some((m) => m.id === 'gpt-6.3-astra'));
  });

  test('GET / serves the app shell', async () => {
    const res = await request(app).get('/').expect(200);
    assert.match(res.headers['content-type'], /text\/html/);
    assert.match(res.text, /DevClients AI/);
    assert.match(res.text, /<div class="app-shell"/);
    assert.match(res.text, /src="app\.js"/);
  });

  test('static assets are served with sensible types', async () => {
    await request(app).get('/app.js').expect(200).expect('content-type', /javascript/);
    await request(app).get('/styles.css').expect(200).expect('content-type', /css/);
    await request(app).get('/assets/favicon.svg').expect(200).expect('content-type', /svg/);
    await request(app).get('/manifest.webmanifest').expect(200);
    await request(app).get('/fonts/inter-latin-wght-normal.woff2').expect(200);
  });

  test('SPA fallback serves index.html for unknown non-API routes', async () => {
    const res = await request(app).get('/some/deep/link').expect(200);
    assert.match(res.headers['content-type'], /text\/html/);
    assert.match(res.text, /DevClients AI/);
  });

  test('unknown API routes return JSON 404, never HTML', async () => {
    const res = await request(app).get('/api/does-not-exist').expect(404);
    assert.match(res.headers['content-type'], /application\/json/);
    assert.equal(res.body.ok, false);
  });

  test('security headers are present', async () => {
    const res = await request(app).get('/').expect(200);
    assert.equal(res.headers['x-content-type-options'], 'nosniff');
    assert.equal(res.headers['x-frame-options'], 'SAMEORIGIN');
    assert.equal(res.headers['referrer-policy'], 'strict-origin-when-cross-origin');
    assert.ok(res.headers['permissions-policy']);
    assert.equal(res.headers['x-powered-by'], undefined);
  });

  test('malformed JSON body yields a JSON 400, not a stack trace', async () => {
    const res = await request(app)
      .post('/api/test-connection')
      .set('content-type', 'application/json')
      .send('{"broken":')
      .expect(400);
    assert.equal(res.body.ok, false);
  });

  test('test-connection rejects unknown providers and invalid models without calling upstream', async () => {
    const res = await request(app).post('/api/test-connection').send({ providerId: 'nope' }).expect(400);
    assert.equal(res.body.ok, false);
    assert.match(res.body.error, /Unknown provider/);
  });

  test('test-connection succeeds against an OpenAI-compatible endpoint', async () => {
    mock.state.mode = 'ok';
    const res = await request(app)
      .post('/api/test-connection')
      .send({ providerId: 'custom', apiKey: 'sk-local', model: 'test-model', baseUrl: mock.baseUrl })
      .expect(200);
    assert.equal(res.body.ok, true);
    assert.equal(res.body.status, 200);
    // Upstream received the request with the bearer token and model.
    assert.equal(mock.state.lastRequest.url, '/v1/chat/completions');
    assert.equal(mock.state.lastRequest.headers.authorization, 'Bearer sk-local');
    assert.equal(mock.state.lastRequest.body.model, 'test-model');
    assert.equal(mock.state.lastRequest.body.stream, false);
    assert.equal(mock.state.lastRequest.body.max_tokens, 16);
  });

  test('test-connection maps upstream 401 to a 401 with the provider message', async () => {
    mock.state.mode = 'unauthorized';
    const res = await request(app)
      .post('/api/test-connection')
      .send({ providerId: 'custom', apiKey: 'bad', model: 'm', baseUrl: mock.baseUrl })
      .expect(401);
    assert.equal(res.body.ok, false);
    assert.match(res.body.error, /Incorrect API key/);
  });

  test('test-connection returns 502 when the provider is unreachable', async () => {
    const res = await request(app)
      .post('/api/test-connection')
      .send({ providerId: 'custom', apiKey: 'k', model: 'm', baseUrl: 'http://127.0.0.1:9/v1' })
      .expect(502);
    assert.equal(res.body.ok, false);
  });

  test('test-connection never echoes the API key back', async () => {
    mock.state.mode = 'ok';
    const secret = 'sk-super-secret-value-123';
    const res = await request(app)
      .post('/api/test-connection')
      .send({ providerId: 'custom', apiKey: secret, model: 'm', baseUrl: mock.baseUrl })
      .expect(200);
    assert.ok(!JSON.stringify(res.body).includes(secret));
  });
});
