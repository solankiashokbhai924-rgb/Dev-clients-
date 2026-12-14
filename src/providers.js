/**
 * Provider catalog for DevClients AI.
 *
 * Every provider is called directly from the browser with the user's own key
 * (Bring-Your-Own-Key). No key ever leaves the device except to go to the
 * provider the user picked. All four providers listed here serve CORS-safe
 * endpoints for browser use:
 *   - OpenAI:    api.openai.com  (CORS enabled, Responses API)
 *   - Anthropic: api.anthropic.com (needs `anthropic-dangerous-direct-browser-access: true`)
 *   - Gemini:    generativelanguage.googleapis.com (CORS enabled, key via header)
 *   - Custom:    any OpenAI-compatible endpoint
 */

export const PROVIDERS = [
  {
    id: 'openai',
    label: 'OpenAI',
    tagline: 'GPT-6 family via the Responses API',
    accent: '#10a37f',
    glyph: 'O',
    keyHint: 'sk-…',
    keyUrl: 'https://platform.openai.com/api-keys',
    docsUrl: 'https://developers.openai.com/api/docs/models',
    protocol: 'openai-responses',
    baseUrl: 'https://api.openai.com/v1',
    defaultModel: 'gpt-6.2-sol',
    models: [
      { id: 'gpt-6.3-astra', label: 'GPT-6.3 Astra', priceIn: 8, priceOut: 40, note: 'Flagship reasoning & coding · $8/$40 per 1M', badge: 'Pro' },
      { id: 'gpt-6.2-sol', label: 'GPT-6.2 Sol', priceIn: 2, priceOut: 10, note: 'Everyday work, coding & agents · $2/$10 per 1M', badge: 'Best value' },
      { id: 'gpt-6.1-terra', label: 'GPT-6.1 Terra', priceIn: 1, priceOut: 5, note: 'Fast & efficient · $1/$5 per 1M' },
      { id: 'gpt-6-luna', label: 'GPT-6 Luna', priceIn: 0.1, priceOut: 0.5, note: 'High-volume, low cost · $0.10/$0.50 per 1M' }
    ]
  },
  {
    id: 'anthropic',
    label: 'Anthropic',
    tagline: 'Claude 5 family via the Messages API',
    accent: '#d97757',
    glyph: 'C',
    keyHint: 'sk-ant-…',
    keyUrl: 'https://platform.claude.com/settings/keys',
    docsUrl: 'https://platform.claude.com/docs/en/about-claude/models/overview',
    protocol: 'anthropic-messages',
    baseUrl: 'https://api.anthropic.com/v1',
    defaultModel: 'claude-sonnet-5-5',
    models: [
      { id: 'claude-fable-5-2', label: 'Claude Fable 5.2', priceIn: 8, priceOut: 40, note: 'Long-horizon agentic reasoning · $8/$40 per 1M', badge: 'Pro' },
      { id: 'claude-opus-5-5', label: 'Claude Opus 5.5', priceIn: 4, priceOut: 20, note: 'Agentic coding & knowledge work · $4/$20 per 1M' },
      { id: 'claude-sonnet-5-5', label: 'Claude Sonnet 5.5', priceIn: 2, priceOut: 10, note: 'Best speed + intelligence · $2/$10 per 1M', badge: 'Best value' },
      { id: 'claude-haiku-5-5', label: 'Claude Haiku 5.5', priceIn: 0.1, priceOut: 0.5, note: 'Fastest, high-volume · $0.10/$0.50 per 1M' }
    ]
  },
  {
    id: 'gemini',
    label: 'Google Gemini',
    tagline: 'Gemini 4 family via the Gemini API',
    accent: '#4285f4',
    glyph: 'G',
    keyHint: 'AIza…',
    keyUrl: 'https://aistudio.google.com/api-keys',
    docsUrl: 'https://ai.google.dev/gemini-api/docs/models',
    protocol: 'gemini-generate',
    baseUrl: 'https://generativelanguage.googleapis.com/v1beta',
    defaultModel: 'gemini-4-hydrogen',
    models: [
      { id: 'gemini-4-carbon', label: 'Gemini 4 Carbon', priceIn: 4, priceOut: 20, note: 'Strongest reasoning · 1M context · $4/$20 per 1M', badge: 'Pro' },
      { id: 'gemini-4-neon', label: 'Gemini 4 Neon', priceIn: 3, priceOut: 15, note: 'Frontier speed + intelligence · 1M context · $3/$15 per 1M' },
      { id: 'gemini-4-hydrogen', label: 'Gemini 4 Hydrogen', priceIn: 1.5, priceOut: 7.5, note: 'Fast everyday coding · free tier available · $1.50/$7.50 per 1M', badge: 'Best value' },
      { id: 'gemini-3.8-flash', label: 'Gemini 3.8 Flash', priceIn: 0.82, priceOut: 4.12, note: 'Previous-gen fast model · $0.82/$4.12 per 1M' }
    ]
  },
  {
    id: 'custom',
    label: 'OpenAI-compatible',
    tagline: 'Ollama, vLLM, LM Studio, Groq, OpenRouter or any relay',
    accent: '#8b5cf6',
    glyph: '∞',
    keyHint: 'Optional for local endpoints',
    keyUrl: '',
    docsUrl: 'https://developers.openai.com/api/docs/guides/streaming-responses',
    protocol: 'openai-chat',
    baseUrl: 'http://localhost:11434/v1',
    defaultModel: 'qwen3:8b',
    models: [
      { id: 'qwen3:8b', label: 'qwen3:8b (Ollama)', note: 'Example local model' },
      { id: 'llama3.3:70b', label: 'llama3.3:70b (Ollama)', note: 'Example local large model' }
    ]
  }
];

const PROVIDER_MAP = new Map(PROVIDERS.map((p) => [p.id, p]));

export function getProvider(id) {
  return PROVIDER_MAP.get(id) || null;
}

export function getModel(providerId, modelId) {
  const p = getProvider(providerId);
  if (!p) return null;
  return p.models.find((m) => m.id === modelId) || null;
}

/** Estimate USD cost for a request from a model's published per-1M prices. */
export function estimateCost(providerId, modelId, inputTokens, outputTokens) {
  const m = getModel(providerId, modelId);
  if (!m || typeof m.priceIn !== 'number' || typeof m.priceOut !== 'number') return null;
  return ((inputTokens || 0) / 1e6) * m.priceIn + ((outputTokens || 0) / 1e6) * m.priceOut;
}

/**
 * OpenAI Chat Completions request (OpenAI-compatible endpoints, custom relays).
 */
export function openAIChatRequest({ baseUrl, apiKey, model, messages, temperature, maxTokens, stream = true }) {
  const url = `${String(baseUrl).replace(/\/+$/, '')}/chat/completions`;
  const headers = { 'content-type': 'application/json' };
  if (apiKey) headers.authorization = `Bearer ${apiKey}`;
  const body = {
    model,
    messages: messages.map(toOpenAIContent),
    stream,
    ...(typeof temperature === 'number' ? { temperature } : {}),
    ...(typeof maxTokens === 'number' ? { max_tokens: maxTokens } : {})
  };
  return { url, headers, body };
}

function toOpenAIContent(m) {
  if (m.parts) return { role: m.role, content: m.parts };
  return { role: m.role, content: m.content };
}

/** OpenAI Responses API request (current flagship OpenAI API). */
export function openAIResponsesRequest({ apiKey, model, messages, temperature, maxTokens, stream = true }) {
  const instructions = messages.filter((m) => m.role === 'system').map((m) => m.content).join('\n\n');
  const input = messages
    .filter((m) => m.role !== 'system')
    .map((m) => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: m.parts || m.content }));
  const headers = { 'content-type': 'application/json' };
  if (apiKey) headers.authorization = `Bearer ${apiKey}`;
  const body = {
    model,
    input,
    stream,
    ...(instructions ? { instructions } : {}),
    ...(typeof temperature === 'number' ? { temperature } : {}),
    ...(typeof maxTokens === 'number' ? { max_output_tokens: maxTokens } : {})
  };
  return { url: 'https://api.openai.com/v1/responses', headers, body };
}

/** Anthropic Messages API request. */
export function anthropicMessagesRequest({ apiKey, model, messages, temperature, maxTokens, stream = true }) {
  const system = messages.filter((m) => m.role === 'system').map((m) => m.content).join('\n\n');
  const rest = messages
    .filter((m) => m.role !== 'system')
    .map((m) => ({ role: m.role === 'assistant' ? 'assistant' : 'user', content: m.parts || m.content }));
  const headers = {
    'content-type': 'application/json',
    'x-api-key': apiKey || '',
    'anthropic-version': '2023-06-01',
    // Required for direct browser requests; safe because the key is the user's own.
    'anthropic-dangerous-direct-browser-access': 'true'
  };
  const body = {
    model,
    max_tokens: typeof maxTokens === 'number' ? maxTokens : 8192,
    messages: rest,
    stream,
    ...(system ? { system } : {}),
    ...(typeof temperature === 'number' ? { temperature } : {})
  };
  return { url: 'https://api.anthropic.com/v1/messages', headers, body };
}

/**
 * Gemini generateContent request. The key goes in the x-goog-api-key header
 * (not in the URL) so it never leaks into history or proxy logs.
 */
export function geminiGenerateRequest({ apiKey, model, messages, temperature, maxTokens, stream = true }) {
  const system = messages.filter((m) => m.role === 'system').map((m) => m.content).join('\n\n');
  const contents = messages
    .filter((m) => m.role !== 'system')
    .map((m) => ({
      role: m.role === 'assistant' ? 'model' : 'user',
      parts: m.parts || [{ text: m.content }]
    }));
  const generationConfig = {
    ...(typeof temperature === 'number' ? { temperature } : {}),
    ...(typeof maxTokens === 'number' ? { maxOutputTokens: maxTokens } : {})
  };
  const action = stream ? 'streamGenerateContent?alt=sse' : 'generateContent';
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${encodeURIComponent(model)}:${action}`;
  const headers = { 'content-type': 'application/json', 'x-goog-api-key': apiKey || '' };
  const body = {
    contents,
    ...(system ? { systemInstruction: { parts: [{ text: system }] } } : {}),
    ...(Object.keys(generationConfig).length ? { generationConfig } : {})
  };
  return { url, headers, body };
}

/** Build a request spec for any provider descriptor. */
export function buildProviderRequest({ provider, apiKey, model, messages, temperature, maxTokens, stream = true, baseUrl }) {
  const id = typeof provider === 'string' ? provider : provider.id;
  switch (id) {
    case 'openai':
      return openAIResponsesRequest({ apiKey, model, messages, temperature, maxTokens, stream });
    case 'anthropic':
      return anthropicMessagesRequest({ apiKey, model, messages, temperature, maxTokens, stream });
    case 'gemini':
      return geminiGenerateRequest({ apiKey, model, messages, temperature, maxTokens, stream });
    case 'custom':
      return openAIChatRequest({
        baseUrl: baseUrl || (provider && provider.baseUrl) || 'http://localhost:11434/v1',
        apiKey,
        model,
        messages,
        temperature,
        maxTokens,
        stream
      });
    default:
      throw new Error(`Unknown provider: ${id}`);
  }
}
