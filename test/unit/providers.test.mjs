import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import {
  PROVIDERS,
  getProvider,
  getModel,
  estimateCost,
  openAIChatRequest,
  openAIResponsesRequest,
  anthropicMessagesRequest,
  geminiGenerateRequest,
  buildProviderRequest
} from '../../src/providers.js';

describe('provider catalog', () => {
  test('contains the four supported providers with unique ids', () => {
    const ids = PROVIDERS.map((p) => p.id);
    assert.deepEqual(ids, ['openai', 'anthropic', 'gemini', 'custom']);
    assert.equal(new Set(ids).size, ids.length);
  });

  test('every provider has models, a default model that exists, and metadata', () => {
    for (const p of PROVIDERS) {
      assert.ok(p.label && p.tagline && p.protocol && p.baseUrl, `metadata for ${p.id}`);
      assert.ok(p.models.length >= 2, `models for ${p.id}`);
      assert.ok(p.models.some((m) => m.id === p.defaultModel), `default model exists for ${p.id}`);
      for (const m of p.models) {
        assert.ok(m.id && m.label && m.note, `model fields for ${p.id}/${m.id}`);
      }
    }
  });

  test('paid models carry positive per-1M prices', () => {
    for (const id of ['openai', 'anthropic', 'gemini']) {
      for (const m of getProvider(id).models) {
        assert.equal(typeof m.priceIn, 'number');
        assert.equal(typeof m.priceOut, 'number');
        assert.ok(m.priceIn > 0 && m.priceOut > 0, `${id}/${m.id}`);
      }
    }
  });

  test('getProvider and getModel return null for unknown values', () => {
    assert.equal(getProvider('nope'), null);
    assert.equal(getModel('openai', 'nope'), null);
    assert.equal(getModel('nope', 'x'), null);
  });

  test('estimateCost computes USD from per-1M prices', () => {
    // gpt-6.2-sol: $2 in / $10 out per 1M
    assert.ok(Math.abs(estimateCost('openai', 'gpt-6.2-sol', 1_000_000, 0) - 2) < 1e-9);
    assert.ok(Math.abs(estimateCost('openai', 'gpt-6.2-sol', 0, 1_000_000) - 10) < 1e-9);
    assert.ok(Math.abs(estimateCost('openai', 'gpt-6.2-sol', 1500, 500) - (0.003 + 0.005)) < 1e-9);
    assert.equal(estimateCost('custom', 'qwen3:8b', 1000, 1000), null);
    assert.equal(estimateCost('openai', 'unknown', 1, 1), null);
  });
});

describe('request builders', () => {
  const messages = [
    { role: 'system', content: 'You are a helpful coding assistant.' },
    { role: 'user', content: 'Hello' },
    { role: 'assistant', content: 'Hi!' },
    { role: 'user', content: 'Write code' }
  ];

  test('OpenAI Responses API request', () => {
    const r = openAIResponsesRequest({ apiKey: 'sk-test', model: 'gpt-6.2-sol', messages, temperature: 0.3, maxTokens: 2048 });
    assert.equal(r.url, 'https://api.openai.com/v1/responses');
    assert.equal(r.headers.authorization, 'Bearer sk-test');
    assert.equal(r.headers['content-type'], 'application/json');
    assert.equal(r.body.model, 'gpt-6.2-sol');
    assert.equal(r.body.stream, true);
    assert.equal(r.body.instructions, 'You are a helpful coding assistant.');
    assert.equal(r.body.temperature, 0.3);
    assert.equal(r.body.max_output_tokens, 2048);
    assert.deepEqual(r.body.input, [
      { role: 'user', content: 'Hello' },
      { role: 'assistant', content: 'Hi!' },
      { role: 'user', content: 'Write code' }
    ]);
  });

  test('Anthropic Messages API request includes browser CORS header', () => {
    const r = anthropicMessagesRequest({ apiKey: 'sk-ant-x', model: 'claude-sonnet-5-5', messages, temperature: 0.5, maxTokens: 4096 });
    assert.equal(r.url, 'https://api.anthropic.com/v1/messages');
    assert.equal(r.headers['x-api-key'], 'sk-ant-x');
    assert.equal(r.headers['anthropic-version'], '2023-06-01');
    assert.equal(r.headers['anthropic-dangerous-direct-browser-access'], 'true');
    assert.equal(r.body.system, 'You are a helpful coding assistant.');
    assert.equal(r.body.max_tokens, 4096);
    assert.equal(r.body.stream, true);
    assert.deepEqual(r.body.messages.map((m) => m.role), ['user', 'assistant', 'user']);
    assert.equal(r.body.messages[0].content, 'Hello');
  });

  test('Anthropic defaults max_tokens when not supplied', () => {
    const r = anthropicMessagesRequest({ apiKey: 'k', model: 'claude-haiku-5-5', messages });
    assert.equal(r.body.max_tokens, 8192);
  });

  test('Gemini streamGenerateContent request sends key in header, not URL', () => {
    const r = geminiGenerateRequest({ apiKey: 'AIza-test', model: 'gemini-4-neon', messages, temperature: 0.2, maxTokens: 1024 });
    assert.equal(r.url, 'https://generativelanguage.googleapis.com/v1beta/models/gemini-4-neon:streamGenerateContent?alt=sse');
    assert.ok(!r.url.includes('AIza-test'), 'API key must not be in the URL');
    assert.equal(r.headers['x-goog-api-key'], 'AIza-test');
    assert.equal(r.body.systemInstruction.parts[0].text, 'You are a helpful coding assistant.');
    assert.deepEqual(r.body.contents.map((c) => c.role), ['user', 'model', 'user']);
    assert.deepEqual(r.body.contents[0].parts, [{ text: 'Hello' }]);
    assert.equal(r.body.generationConfig.temperature, 0.2);
    assert.equal(r.body.generationConfig.maxOutputTokens, 1024);
  });

  test('Gemini non-streaming uses generateContent without alt=sse', () => {
    const r = geminiGenerateRequest({ apiKey: 'k', model: 'gemini-4-carbon', messages, stream: false });
    assert.equal(r.url, 'https://generativelanguage.googleapis.com/v1beta/models/gemini-4-carbon:generateContent');
  });

  test('OpenAI-compatible chat request trims trailing slashes and omits empty auth', () => {
    const r = openAIChatRequest({ baseUrl: 'http://localhost:11434/v1/', apiKey: '', model: 'qwen3:8b', messages });
    assert.equal(r.url, 'http://localhost:11434/v1/chat/completions');
    assert.equal(r.headers.authorization, undefined);
    assert.equal(r.body.model, 'qwen3:8b');
    assert.equal(r.body.messages[0].role, 'system');
    assert.equal(r.body.stream, true);
  });

  test('buildProviderRequest dispatches correctly and rejects unknown providers', () => {
    assert.ok(buildProviderRequest({ provider: 'openai', apiKey: 'k', model: 'gpt-6.2-sol', messages }).url.endsWith('/responses'));
    assert.ok(buildProviderRequest({ provider: 'anthropic', apiKey: 'k', model: 'claude-sonnet-5-5', messages }).url.endsWith('/messages'));
    assert.ok(buildProviderRequest({ provider: 'gemini', apiKey: 'k', model: 'gemini-4-hydrogen', messages }).url.includes('streamGenerateContent'));
    assert.ok(buildProviderRequest({ provider: 'custom', baseUrl: 'http://x/v1', model: 'm', messages }).url === 'http://x/v1/chat/completions');
    assert.throws(() => buildProviderRequest({ provider: 'nope', apiKey: 'k', model: 'm', messages }), /Unknown provider/);
  });

  test('multimodal parts are forwarded for OpenAI-compatible providers', () => {
    const r = openAIChatRequest({
      baseUrl: 'http://x/v1',
      apiKey: 'k',
      model: 'm',
      messages: [{ role: 'user', content: '', parts: [{ type: 'text', text: 'hi' }] }]
    });
    assert.deepEqual(r.body.messages[0], { role: 'user', content: [{ type: 'text', text: 'hi' }] });
  });
});
