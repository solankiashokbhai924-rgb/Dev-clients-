/**
 * Streaming protocol parsers for DevClients AI.
 *
 * Pure functions, no DOM access -> unit-testable in Node.
 * Each parser consumes parsed SSE events ({ event, data })
 * and returns { text, reasoning, usage, done, toolCalls } adjustments.
 */

export function parseSSEBuffer(buffer, { flush = false } = {}) {
  // Returns { events: [{event, data}], rest: string }
  const events = [];
  let rest = buffer.replace(/\r\n/g, '\n');
  let idx;
  while ((idx = rest.indexOf('\n\n')) !== -1) {
    const raw = rest.slice(0, idx);
    rest = rest.slice(idx + 2);
    const ev = parseSSEBlock(raw);
    if (ev) events.push(ev);
  }
  if (flush && rest.trim()) {
    const ev = parseSSEBlock(rest);
    if (ev) events.push(ev);
    rest = '';
  }
  return { events, rest };
}

export function parseSSEBlock(raw) {
  let event = 'message';
  const dataLines = [];
  for (const line of raw.split('\n')) {
    if (!line || line.startsWith(':')) continue;
    const colon = line.indexOf(':');
    const field = colon === -1 ? line : line.slice(0, colon);
    let value = colon === -1 ? '' : line.slice(colon + 1);
    if (value.startsWith(' ')) value = value.slice(1);
    if (field === 'event') event = value;
    else if (field === 'data') dataLines.push(value);
  }
  if (!dataLines.length) return null;
  const data = dataLines.join('\n');
  if (data === '[DONE]') return { event: 'done', data: null };
  try {
    return { event, data: JSON.parse(data) };
  } catch {
    return { event, data: null, raw: data };
  }
}

function emptyDelta() {
  return { text: '', reasoning: '', usage: null, done: false };
}

/** OpenAI Responses API SSE events */
export function handleOpenAIResponsesEvent(ev) {
  const d = emptyDelta();
  if (!ev) return d;
  const { event, data } = ev;
  if (event === 'done' || data === null) {
    if (event === 'done') d.done = true;
    return d;
  }
  if (event === 'response.output_text.delta' && typeof data.delta === 'string') {
    d.text = data.delta;
  } else if (event === 'response.reasoning_summary_text.delta' && typeof data.delta === 'string') {
    d.reasoning = data.delta;
  } else if (event === 'response.reasoning_text.delta' && typeof data.delta === 'string') {
    d.reasoning = data.delta;
  } else if (event === 'response.completed' || event === 'response.failed' || event === 'response.incomplete') {
    d.done = true;
    const resp = data.response || {};
    if (resp.usage) {
      d.usage = {
        input: resp.usage.input_tokens || 0,
        output: resp.usage.output_tokens || 0
      };
    }
    if (event === 'response.failed') {
      d.error = (resp.error && resp.error.message) || 'Response failed';
    }
  } else if (event === 'error' || (data.error && event !== 'response.output_item.added')) {
    d.error = (data.error && data.error.message) || data.message || 'Provider error';
  }
  return d;
}

/** OpenAI Chat Completions SSE chunks (and Custom OpenAI-compatible endpoints) */
export function handleOpenAIChatEvent(ev) {
  const d = emptyDelta();
  if (!ev) return d;
  if (ev.event === 'done') {
    d.done = true;
    return d;
  }
  const data = ev.data;
  if (!data) return d;
  if (data.error) {
    d.error = data.error.message || String(data.error);
    return d;
  }
  if (Array.isArray(data.choices)) {
    for (const ch of data.choices) {
      const delta = ch && ch.delta;
      if (!delta) continue;
      const content = typeof delta.content === 'string' ? delta.content : '';
      d.text += content;
      if (typeof delta.reasoning_content === 'string') d.reasoning += delta.reasoning_content;
      if (typeof delta.reasoning === 'string') d.reasoning += delta.reasoning;
      if (ch.finish_reason) d.done = true;
    }
  }
  if (data.usage) {
    d.usage = { input: data.usage.prompt_tokens || 0, output: data.usage.completion_tokens || 0 };
  }
  return d;
}

/** Anthropic Messages API SSE events */
export function handleAnthropicEvent(ev) {
  const d = emptyDelta();
  if (!ev) return d;
  if (ev.event === 'done') {
    d.done = true;
    return d;
  }
  const data = ev.data;
  if (!data) return d;
  switch (ev.event) {
    case 'content_block_delta': {
      const delta = data.delta || {};
      if (delta.type === 'text_delta' && typeof delta.text === 'string') d.text = delta.text;
      else if (delta.type === 'thinking_delta' && typeof delta.thinking === 'string') d.reasoning = delta.thinking;
      break;
    }
    case 'message_delta': {
      if (data.usage && typeof data.usage.output_tokens === 'number') {
        // message_delta carries output_tokens; input_tokens may be absent — never zero it out.
        const inputTokens = data.message && data.message.usage && typeof data.message.usage.input_tokens === 'number'
          ? data.message.usage.input_tokens
          : undefined;
        d.usage = { output: data.usage.output_tokens, ...(inputTokens !== undefined ? { input: inputTokens } : {}) };
      }
      if (data.delta && data.delta.stop_reason) d.done = true;
      break;
    }
    case 'message_start': {
      const u = data.message && data.message.usage;
      if (u) d.usage = { input: u.input_tokens || 0, output: u.output_tokens || 0 };
      break;
    }
    case 'message_stop':
      d.done = true;
      break;
    case 'error':
      d.error = (data.error && data.error.message) || 'Provider error';
      break;
    default:
      break;
  }
  return d;
}

/** Gemini streamGenerateContent?alt=sse events */
export function handleGeminiEvent(ev) {
  const d = emptyDelta();
  if (!ev) return d;
  if (ev.event === 'done') {
    d.done = true;
    return d;
  }
  const data = ev.data;
  if (!data) return d;
  if (data.error) {
    d.error = data.error.message || String(data.error);
    return d;
  }
  const cand = data.candidates && data.candidates[0];
  if (cand) {
    const parts = (cand.content && cand.content.parts) || [];
    for (const part of parts) {
      if (typeof part.text === 'string') {
        if (part.thought === true) d.reasoning += part.text;
        else d.text += part.text;
      }
    }
    if (cand.finishReason && cand.finishReason !== 'FINISH_REASON_UNSPECIFIED') d.done = true;
  }
  if (data.usageMetadata) {
    d.usage = {
      input: data.usageMetadata.promptTokenCount || 0,
      output: data.usageMetadata.candidatesTokenCount || 0
    };
  }
  if (data.promptFeedback && data.promptFeedback.blockReason) {
    d.error = `Blocked: ${data.promptFeedback.blockReason}`;
  }
  return d;
}

/**
 * Merge usage objects coming from multiple stream events without letting a
 * missing/zero field erase a previously known one.
 */
export function mergeUsage(prev, next) {
  if (!prev && !next) return null;
  const p = prev || {};
  const n = next || {};
  const pick = (key) => {
    if (typeof n[key] === 'number' && (n[key] > 0 || typeof p[key] !== 'number')) return n[key];
    if (typeof p[key] === 'number') return p[key];
    return 0;
  };
  return { ...p, ...n, input: pick('input'), output: pick('output') };
}

export function streamHandlerFor(providerId) {
  switch (providerId) {
    case 'openai':
      return handleOpenAIResponsesEvent;
    case 'anthropic':
      return handleAnthropicEvent;
    case 'gemini':
      return handleGeminiEvent;
    case 'custom':
    default:
      return handleOpenAIChatEvent;
  }
}

/**
 * Extract a readable error message from a non-OK fetch response body.
 */
export function extractErrorMessage(status, bodyText) {
  let message = '';
  try {
    const j = JSON.parse(bodyText);
    message =
      (j.error && (typeof j.error === 'string' ? j.error : j.error.message)) ||
      j.message ||
      '';
  } catch {
    message = (bodyText || '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 240);
  }
  if (!message) {
    if (status === 401) message = 'Invalid or missing API key.';
    else if (status === 403) message = 'Access denied — check that your key has access to this model.';
    else if (status === 404) message = 'Model or endpoint not found.';
    else if (status === 429) message = 'Rate limit reached or quota exhausted. Try again shortly.';
    else if (status >= 500) message = 'The provider is having problems right now. Try again shortly.';
    else message = `Request failed with HTTP ${status}.`;
  }
  return message;
}

/**
 * Merge streamed message lists when a provider sends cumulative text
 * (Gemini SSE sends full candidate text per event in some deployments).
 */
export function mergeCumulative(previous, incoming) {
  if (!incoming) return previous;
  if (incoming.startsWith(previous)) return incoming;
  return previous + incoming;
}
