import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import {
  parseSSEBuffer,
  parseSSEBlock,
  handleOpenAIResponsesEvent,
  handleOpenAIChatEvent,
  handleAnthropicEvent,
  handleGeminiEvent,
  streamHandlerFor,
  extractErrorMessage,
  mergeCumulative,
  mergeUsage
} from '../../client/streams.js';

describe('SSE parser', () => {
  test('parses complete events and keeps partial remainder', () => {
    const input = 'event: a\ndata: {"x":1}\n\nevent: b\ndata: {"x":2}\n\nevent: c\ndata: {"x":';
    const { events, rest } = parseSSEBuffer(input);
    assert.equal(events.length, 2);
    assert.deepEqual(events[0], { event: 'a', data: { x: 1 } });
    assert.deepEqual(events[1], { event: 'b', data: { x: 2 } });
    assert.equal(rest, 'event: c\ndata: {"x":');
  });

  test('normalises CRLF and handles [DONE]', () => {
    const { events } = parseSSEBuffer('data: {"a":1}\r\n\r\ndata: [DONE]\r\n\r\n');
    assert.equal(events.length, 2);
    assert.deepEqual(events[0].data, { a: 1 });
    assert.equal(events[1].event, 'done');
    assert.equal(events[1].data, null);
  });

  test('ignores comments/keep-alives and multi-line data', () => {
    const { events } = parseSSEBuffer(': ping\n\nevent: message\ndata: line1\ndata: line2\n\n');
    assert.equal(events.length, 1);
  });

  test('parseSSEBlock handles multi-line data that is not JSON', () => {
    const ev = parseSSEBlock('event: x\ndata: not json\ndata: still');
    assert.equal(ev.event, 'x');
    assert.equal(ev.data, null);
    assert.equal(ev.raw, 'not json\nstill');
  });

  test('flush emits a trailing event without the blank line', () => {
    const { events, rest } = parseSSEBuffer('data: {"last":true}', { flush: true });
    assert.equal(rest, '');
    assert.deepEqual(events[0].data, { last: true });
  });
});

describe('OpenAI Responses API events', () => {
  test('text delta', () => {
    const d = handleOpenAIResponsesEvent({ event: 'response.output_text.delta', data: { delta: 'Hello' } });
    assert.equal(d.text, 'Hello');
    assert.equal(d.done, false);
  });
  test('reasoning delta', () => {
    const d = handleOpenAIResponsesEvent({ event: 'response.reasoning_summary_text.delta', data: { delta: 'hmm' } });
    assert.equal(d.reasoning, 'hmm');
  });
  test('completed event carries usage', () => {
    const d = handleOpenAIResponsesEvent({ event: 'response.completed', data: { response: { usage: { input_tokens: 12, output_tokens: 34 } } } });
    assert.equal(d.done, true);
    assert.deepEqual(d.usage, { input: 12, output: 34 });
  });
  test('failed event surfaces error', () => {
    const d = handleOpenAIResponsesEvent({ event: 'response.failed', data: { response: { error: { message: 'boom' } } } });
    assert.equal(d.error, 'boom');
    assert.equal(d.done, true);
  });
  test('error event surfaces message', () => {
    const d = handleOpenAIResponsesEvent({ event: 'error', data: { message: 'rate limited' } });
    assert.equal(d.error, 'rate limited');
  });
});

describe('OpenAI Chat Completions events (custom provider)', () => {
  test('delta content + finish_reason', () => {
    const d = handleOpenAIChatEvent({ event: 'message', data: { choices: [{ delta: { content: 'Hi' } }] } });
    assert.equal(d.text, 'Hi');
    const end = handleOpenAIChatEvent({ event: 'message', data: { choices: [{ delta: {}, finish_reason: 'stop' }] } });
    assert.equal(end.done, true);
  });
  test('reasoning_content is captured', () => {
    const d = handleOpenAIChatEvent({ event: 'message', data: { choices: [{ delta: { reasoning_content: 'think' } }] } });
    assert.equal(d.reasoning, 'think');
  });
  test('usage chunk', () => {
    const d = handleOpenAIChatEvent({ event: 'message', data: { choices: [], usage: { prompt_tokens: 5, completion_tokens: 7 } } });
    assert.deepEqual(d.usage, { input: 5, output: 7 });
  });
  test('[DONE] marker', () => {
    const d = handleOpenAIChatEvent({ event: 'done', data: null });
    assert.equal(d.done, true);
  });
});

describe('Anthropic Messages events', () => {
  test('text_delta', () => {
    const d = handleAnthropicEvent({ event: 'content_block_delta', data: { delta: { type: 'text_delta', text: 'Yo' } } });
    assert.equal(d.text, 'Yo');
  });
  test('thinking_delta', () => {
    const d = handleAnthropicEvent({ event: 'content_block_delta', data: { delta: { type: 'thinking_delta', thinking: 'wait' } } });
    assert.equal(d.reasoning, 'wait');
  });
  test('message_start usage + message_delta stop', () => {
    const start = handleAnthropicEvent({ event: 'message_start', data: { message: { usage: { input_tokens: 9, output_tokens: 1 } } } });
    assert.deepEqual(start.usage, { input: 9, output: 1 });
    const delta = handleAnthropicEvent({ event: 'message_delta', data: { delta: { stop_reason: 'end_turn' }, usage: { output_tokens: 20 } } });
    assert.equal(delta.done, true);
    assert.equal(delta.usage.output, 20);
  });
  test('message_stop and error', () => {
    assert.equal(handleAnthropicEvent({ event: 'message_stop', data: {} }).done, true);
    assert.equal(handleAnthropicEvent({ event: 'error', data: { error: { message: 'overloaded' } } }).error, 'overloaded');
  });
});

describe('Gemini events', () => {
  test('candidate text and finishReason', () => {
    const d = handleGeminiEvent({ event: 'message', data: { candidates: [{ content: { parts: [{ text: 'Hello' }] }, finishReason: 'STOP' }] } });
    assert.equal(d.text, 'Hello');
    assert.equal(d.done, true);
  });
  test('thought parts go to reasoning', () => {
    const d = handleGeminiEvent({ event: 'message', data: { candidates: [{ content: { parts: [{ text: 'hmm', thought: true }, { text: 'answer' }] } }] } });
    assert.equal(d.reasoning, 'hmm');
    assert.equal(d.text, 'answer');
  });
  test('usage metadata', () => {
    const d = handleGeminiEvent({ event: 'message', data: { usageMetadata: { promptTokenCount: 4, candidatesTokenCount: 8 } } });
    assert.deepEqual(d.usage, { input: 4, output: 8 });
  });
  test('prompt feedback block becomes error', () => {
    const d = handleGeminiEvent({ event: 'message', data: { promptFeedback: { blockReason: 'SAFETY' } } });
    assert.match(d.error, /SAFETY/);
  });
});

describe('stream handler dispatch', () => {
  test('routes each provider id', () => {
    assert.equal(streamHandlerFor('openai'), handleOpenAIResponsesEvent);
    assert.equal(streamHandlerFor('anthropic'), handleAnthropicEvent);
    assert.equal(streamHandlerFor('gemini'), handleGeminiEvent);
    assert.equal(streamHandlerFor('custom'), handleOpenAIChatEvent);
    assert.equal(streamHandlerFor('anything-else'), handleOpenAIChatEvent);
  });
});

describe('error extraction', () => {
  test('reads provider JSON error.message', () => {
    const msg = extractErrorMessage(401, JSON.stringify({ error: { message: 'Incorrect API key' } }));
    assert.equal(msg, 'Incorrect API key');
  });
  test('falls back to status-based messages', () => {
    assert.match(extractErrorMessage(401, ''), /Invalid or missing API key/);
    assert.match(extractErrorMessage(429, '{}'), /Rate limit/);
    assert.match(extractErrorMessage(500, ''), /provider is having problems/);
    assert.match(extractErrorMessage(418, ''), /HTTP 418/);
  });
  test('strips HTML from non-JSON bodies', () => {
    const msg = extractErrorMessage(502, '<html><body><h1>Bad Gateway</h1></body></html>');
    assert.equal(msg, 'Bad Gateway');
  });
});

describe('mergeUsage', () => {
  test('keeps input tokens from message_start when message_delta omits them', () => {
    assert.deepEqual(mergeUsage({ input: 40, output: 1 }, { output: 12 }), { input: 40, output: 12 });
  });
  test('fills missing fields and handles nulls', () => {
    assert.deepEqual(mergeUsage(null, { input: 5, output: 6 }), { input: 5, output: 6 });
    assert.deepEqual(mergeUsage({ input: 5, output: 6 }, null), { input: 5, output: 6 });
    assert.equal(mergeUsage(null, null), null);
  });
  test('a zero from a later event does not erase a known non-zero value', () => {
    assert.deepEqual(mergeUsage({ input: 40, output: 1 }, { input: 0, output: 12 }), { input: 40, output: 12 });
  });
});

describe('mergeCumulative', () => {
  test('handles cumulative and delta-style text', () => {
    assert.equal(mergeCumulative('Hel', 'Hello'), 'Hello');
    assert.equal(mergeCumulative('Hello', ' world'), 'Hello world');
    assert.equal(mergeCumulative('', 'x'), 'x');
  });
});
