/**
 * Browser-side API client for DevClients AI.
 *
 * Calls each provider directly over HTTPS with the user's own key (BYOK).
 * Every provider is CORS-friendly:
 *  - OpenAI Responses API: CORS enabled
 *  - Anthropic Messages API: needs anthropic-dangerous-direct-browser-access: true
 *  - Gemini API: CORS enabled; key sent via x-goog-api-key header
 *  - OpenAI-compatible base URLs (Ollama, vLLM, etc.): usually CORS enabled
 */
import {
  parseSSEBuffer,
  streamHandlerFor,
  extractErrorMessage,
  mergeUsage
} from './streams.js';
import { estimateCost } from '../src/providers.js';
import { buildSystemPrompt } from './modes.js';

const DEFAULT_TIMEOUT_MS = 180000;
// Max output tokens per provider request.
const DEFAULT_MAX_TOKENS = 8192;

/** Rough token estimate when the provider does not return usage. */
export function estimateTokens(text) {
  const s = String(text || '');
  if (!s) return 0;
  // ~4 chars/token for English + code; Gujarati is denser per token.
  return Math.max(1, Math.ceil(s.length / 4));
}

function buildRequest({ provider, apiKey, model, messages, temperature, maxTokens, baseUrl, stream }) {
  const sys = messages.filter((m) => m.role === 'system');
  const rest = messages.filter((m) => m.role !== 'system');

  if (provider === 'openai') {
    const instructions = sys.map((m) => m.content).join('\n\n');
    const input = rest.map((m) => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: m.content }));
    return {
      url: 'https://api.openai.com/v1/responses',
      headers: { 'content-type': 'application/json', authorization: `Bearer ${apiKey}` },
      body: {
        model, input, stream,
        ...(instructions ? { instructions } : {}),
        ...(typeof temperature === 'number' ? { temperature } : {}),
        ...(typeof maxTokens === 'number' ? { max_output_tokens: maxTokens } : {})
      }
    };
  }

  if (provider === 'anthropic') {
    const system = sys.map((m) => m.content).join('\n\n');
    const msgs = rest.map((m) => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: m.content }));
    return {
      url: 'https://api.anthropic.com/v1/messages',
      headers: {
        'content-type': 'application/json',
        'x-api-key': apiKey,
        'anthropic-version': '2023-06-01',
        'anthropic-dangerous-direct-browser-access': 'true'
      },
      body: {
        model,
        max_tokens: typeof maxTokens === 'number' ? maxTokens : DEFAULT_MAX_TOKENS,
        messages: msgs,
        stream,
        ...(system ? { system } : {}),
        ...(typeof temperature === 'number' ? { temperature } : {})
      }
    };
  }

  if (provider === 'gemini') {
    const system = sys.map((m) => m.content).join('\n\n');
    const contents = rest.map((m) => ({
      role: m.role === 'assistant' ? 'model' : 'user',
      parts: [{ text: m.content }]
    }));
    const generationConfig = {
      ...(typeof temperature === 'number' ? { temperature } : {}),
      ...(typeof maxTokens === 'number' ? { maxOutputTokens: maxTokens } : {})
    };
    return {
      url: `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:${stream ? 'streamGenerateContent?alt=sse' : 'generateContent'}`,
      headers: { 'content-type': 'application/json', 'x-goog-api-key': apiKey },
      body: {
        contents,
        ...(system ? { systemInstruction: { parts: [{ text: system }] } } : {}),
        ...(Object.keys(generationConfig).length ? { generationConfig } : {})
      }
    };
  }

  // Custom: OpenAI-compatible chat completions
  const base = String(baseUrl || 'http://localhost:11434/v1').replace(/\/+$/, '');
  const headers = { 'content-type': 'application/json' };
  if (apiKey) headers.authorization = `Bearer ${apiKey}`;
  return {
    url: `${base}/chat/completions`,
    headers,
    body: {
      model,
      messages: messages.map((m) => ({ role: m.role, content: m.content })),
      stream,
      ...(typeof temperature === 'number' ? { temperature } : {}),
      ...(typeof maxTokens === 'number' ? { max_tokens: maxTokens } : {})
    }
  };
}

/**
 * Stream a chat completion.
 *
 * @returns {Promise<{text:string, reasoning:string, usage:{input:number,output:number}, cost:number|null}>}
 */
export async function streamChat({
  provider = 'openai',
  apiKey = '',
  model,
  messages,
  temperature = 0.4,
  maxTokens,
  baseUrl,
  modeId = 'coder',
  customPrompt = '',
  language = 'en',
  signal,
  onDelta,
  onReasoning,
  onUsage,
  onProviderEvent
}) {
  const full = [{ role: 'system', content: buildSystemPrompt({ modeId, customPrompt, language }) }, ...messages];
  const spec = buildRequest({
    provider, apiKey, model, messages: full, temperature,
    maxTokens: maxTokens || DEFAULT_MAX_TOKENS, baseUrl, stream: true
  });

  let res;
  try {
    res = await fetch(spec.url, {
      method: 'POST',
      headers: spec.headers,
      body: JSON.stringify(spec.body),
      signal
    });
  } catch (err) {
    if (err && err.name === 'AbortError') throw Object.assign(new Error('stopped'), { aborted: true });
    throw new Error(
      'Network/CORS error: the browser could not reach the provider. ' +
      'Check your internet connection, confirm the API key is valid, and for local endpoints make sure CORS is enabled. ' +
      '(Example: Ollama needs OLLAMA_ORIGINS="*".)'
    );
  }

  if (!res.ok) {
    const errText = await res.text().catch(() => '');
    const msg = extractErrorMessage(res.status, errText);
    throw Object.assign(new Error(`${msg} (HTTP ${res.status})`), { status: res.status });
  }

  if (!res.body || typeof res.body.getReader !== 'function') {
    // Non-streaming fallback (unlikely) — parse as text or JSON.
    const raw = await res.text();
    const text = parseNonStreaming(provider, raw);
    if (text) onDelta && onDelta(text);
    return finishResult({ text, reasoning: '', usage: null, provider, model, messages: full });
  }

  const handler = streamHandlerFor(provider);
  const reader = res.body.getReader();
  const decoder = new TextDecoder('utf-8');
  let buffer = '';
  let text = '';
  let reasoning = '';
  let usage = null;
  let prevGeminiLen = 0;

  try {
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      const { events, rest } = parseSSEBuffer(buffer);
      buffer = rest;
      let streamDone = false;
      for (const ev of events) {
        const d = handler(ev);
        if (d.error) throw new Error(d.error);
        if (d.reasoning) {
          reasoning += d.reasoning;
          onReasoning && onReasoning(reasoning);
        }
        if (d.text) {
          let piece = d.text;
          // Some Gemini deployments send cumulative text; diff it.
          if (provider === 'gemini' && piece.length > prevGeminiLen && piece.startsWith(text)) {
            piece = piece.slice(text.length);
          }
          prevGeminiLen = Math.max(prevGeminiLen, text.length + piece.length);
          if (piece) {
            text += piece;
            onDelta && onDelta(piece, text);
          }
        }
        if (d.usage) {
          usage = mergeUsage(usage, d.usage);
          onUsage && onUsage(usage);
        }
        if (d.done) streamDone = true;
        onProviderEvent && onProviderEvent(ev, d);
      }
      if (streamDone && provider !== 'openai') {
        // For chat-completions/Anthropic/Gemini, finish_reason means we can stop reading.
        // OpenAI Responses waits for response.completed which is the last event anyway.
        break;
      }
    }
    // Flush remainder.
    const flushed = parseSSEBuffer(buffer, { flush: true });
    for (const ev of flushed.events) {
      const d = handler(ev);
      if (d.error) throw new Error(d.error);
      if (d.text && provider !== 'gemini') { text += d.text; onDelta && onDelta(d.text, text); }
      if (d.usage) { usage = mergeUsage(usage, d.usage); onUsage && onUsage(usage); }
    }
  } catch (err) {
    if (err && err.name === 'AbortError') throw Object.assign(new Error('stopped'), { aborted: true });
    throw err;
  } finally {
    try { reader.releaseLock(); } catch { /* ignore */ }
  }

  return finishResult({ text, reasoning, usage, provider, model, messages: full, onUsage });
}

function parseNonStreaming(provider, raw) {
  try {
    const j = JSON.parse(raw);
    if (provider === 'openai') return j.output_text || extractResponsesText(j);
    if (provider === 'anthropic') return (j.content || []).filter((b) => b.type === 'text').map((b) => b.text).join('');
    if (provider === 'gemini') return (((j.candidates || [])[0] || {}).content?.parts || []).map((p) => p.text || '').join('');
    return (((j.choices || [])[0] || {}).message || {}).content || '';
  } catch {
    return raw || '';
  }
}

function extractResponsesText(j) {
  const out = j.output || [];
  const parts = [];
  for (const item of out) {
    for (const c of item.content || []) {
      if (c.type === 'output_text' && c.text) parts.push(c.text);
    }
  }
  return parts.join('');
}

function finishResult({ text, reasoning, usage, provider, model, messages, onUsage }) {
  const finalUsage = usage && (usage.input || usage.output)
    ? { input: usage.input || 0, output: usage.output || 0, estimated: false }
    : {
        input: messages.reduce((n, m) => n + estimateTokens(m.content), 0),
        output: estimateTokens(text),
        estimated: true
      };
  onUsage && onUsage(finalUsage);
  const cost = estimateCost(provider, model, finalUsage.input, finalUsage.output);
  return { text, reasoning, usage: finalUsage, cost };
}

/**
 * Lightweight connection test straight from the browser (1-token request).
 * Returns { ok: boolean, error?: string, latencyMs: number }.
 */
export async function testConnection({ provider, apiKey, model, baseUrl }) {
  const started = performance.now();
  const spec = buildRequest({
    provider,
    apiKey,
    model,
    messages: [{ role: 'user', content: 'Reply with the single word: OK' }],
    maxTokens: 8,
    baseUrl,
    stream: false
  });
  try {
    const res = await fetch(spec.url, {
      method: 'POST',
      headers: spec.headers,
      body: JSON.stringify(spec.body)
    });
    const latencyMs = Math.round(performance.now() - started);
    if (!res.ok) {
      const t = await res.text().catch(() => '');
      return { ok: false, error: extractErrorMessage(res.status, t), status: res.status, latencyMs };
    }
    await res.text().catch(() => '');
    return { ok: true, latencyMs };
  } catch (err) {
    return {
      ok: false,
      error: 'Could not reach the provider from this browser (network or CORS blocked).',
      latencyMs: Math.round(performance.now() - started)
    };
  }
}

/**
 * Local demo streaming — no network call is made. Used by the "Try demo" button
 * and by the automated end-to-end tests so the full UI can be exercised without
 * an API key.
 */
export function demoStream({ messages, modeId = 'coder', language = 'en', signal, onDelta, onReasoning, onUsage, speed = 28 }) {
  const last = [...(messages || [])].reverse().find((m) => m.role === 'user');
  const q = (last && last.content ? String(last.content) : '').trim();
  const shortQ = q.length > 80 ? `${q.slice(0, 77)}…` : q || 'your idea';

  const sample = language === 'gu'
    ? `### ડેમો જવાબ\n\nતમે પૂછ્યું: **${shortQ}**\n\nઆ **ડેમો મોડ** છે — કોઈ AI મોડેલ કૉલ થતું નથી. અસલી જવાબ માટે Settings > Connection માં તમારી API કી ઉમેરો.\n\n\`\`\`js\n// Super Coder mode - example\nasync function buildApp(idea) {\n  const plan = await think(idea);\n  return plan.steps.map((s) => ({\n    ...s,\n    status: 'ready',\n  }));\n}\n\`\`\`\n\n1. પ્રોવાઇડર પસંદ કરો (OpenAI / Anthropic / Gemini)\n2. કી ઉમેરો અને **Test connection** દબાવો\n3. મોડ પસંદ કરીને પૂછો — જવાબ સ્ટ્રીમ થશે`
    : `### Demo answer\n\nYou asked: **${shortQ}**\n\nThis is **demo mode** — no AI model was called. Add your API key in **Settings > Connection** to get real answers from ${modeId === 'coder' ? 'Super Coder mode' : `the ${modeId} mode`}.\n\nHere is an example of what a streamed answer looks like:\n\n\`\`\`js\n// Super Coder mode — example scaffold\nasync function buildApp(idea) {\n  const plan = await think(idea);\n  return plan.steps.map((s) => ({\n    ...s,\n    status: 'ready',\n  }));\n}\n\`\`\`\n\n1. Pick a provider (OpenAI / Anthropic / Gemini)\n2. Add your key and press **Test connection**\n3. Choose a mode and ask — the answer streams token by token.`;

  const reasoningText = language === 'gu'
    ? 'ડેમો: કોઈ મોડેલ કૉલ થતું નથી, ફક્ત UI દેખાડવા માટે…'
    : 'Demo: no model is called; streaming a local sample to preview the UI…';

  return new Promise((resolve) => {
    let i = 0;
    let r = 0;
    let stopped = false;
    const timers = [];

    const cleanup = () => { stopped = true; timers.forEach(clearTimeout); };
    if (signal) {
      if (signal.aborted) { stopped = true; }
      else signal.addEventListener('abort', () => { cleanup(); resolve({ text: '', reasoning: '', stopped: true }); }, { once: true });
    }

    const stepReasoning = () => {
      if (stopped) return;
      const chunk = 6;
      if (r < reasoningText.length) {
        r += chunk;
        onReasoning && onReasoning(reasoningText.slice(0, r));
        timers.push(setTimeout(stepReasoning, speed));
      } else {
        step();
      }
    };

    const step = () => {
      if (stopped) return;
      const chunk = 3;
      if (i < sample.length) {
        const next = sample.slice(i, i + chunk);
        i += chunk;
        onDelta && onDelta(next, sample.slice(0, i));
        timers.push(setTimeout(step, speed));
      } else {
        const usage = { input: estimateTokens(shortQ) + 60, output: estimateTokens(sample), estimated: true };
        onUsage && onUsage(usage);
        resolve({ text: sample, reasoning: reasoningText, usage, cost: null, demo: true });
      }
    };

    timers.push(setTimeout(stepReasoning, 80));
  });
}
