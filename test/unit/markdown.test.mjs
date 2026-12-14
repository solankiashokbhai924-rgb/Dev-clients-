import { test, describe, before } from 'node:test';
import assert from 'node:assert/strict';
import { JSDOM } from 'jsdom';

let md;

before(async () => {
  const dom = new JSDOM('<!doctype html><html><body></body></html>');
  globalThis.window = dom.window;
  globalThis.document = dom.window.document;
  globalThis.Node = dom.window.Node;
  md = await import('../../client/markdown.js');
});

describe('markdown rendering', () => {
  test('renders headings, lists, tables and links', () => {
    const html = md.renderMarkdown('# Title\n\n- one\n- two\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n[x](https://example.com)');
    assert.match(html, /<h1>Title<\/h1>/);
    assert.match(html, /<li>one<\/li>/);
    assert.match(html, /<table>/);
    assert.match(html, /href="https:\/\/example\.com"/);
    assert.match(html, /target="_blank"/);
    assert.match(html, /rel="noopener noreferrer nofollow"/);
  });

  test('renders fenced code with language class and copy/download controls', () => {
    const html = md.renderMarkdown('```js\nconst x = 1;\n```');
    assert.match(html, /class="code-block" data-lang="js"/);
    assert.match(html, /data-code-action="copy"/);
    assert.match(html, /data-code-action="download"/);
    assert.match(html, /class="hljs language-js"/);
    assert.match(html, /hljs-keyword/);
  });

  test('unknown language falls back to a guessed language label', () => {
    const plain = md.renderMarkdown('```notalang\njust some plain words here\n```');
    assert.match(plain, /data-lang="plaintext"/);
    const guess = md.renderMarkdown('```notalang\n<script>alert(1)</script>\n```');
    assert.match(guess, /data-lang="html"/);
    assert.ok(!guess.includes('<script>alert(1)</script>'));
  });

  test('strips dangerous HTML, event handlers and javascript: URLs', () => {
    const html = md.renderMarkdown('<img src=x onerror=alert(1)>\n\n<script>alert(2)</script>\n\n[click](javascript:alert(3))\n\n<iframe src="https://evil"></iframe>');
    assert.ok(!/onerror/i.test(html), 'no onerror handler');
    assert.ok(!/<script/i.test(html), 'no script tag');
    assert.ok(!/<iframe/i.test(html), 'no iframe');
    assert.ok(!/javascript:/i.test(html), 'no javascript URL');
  });

  test('escapes HTML inside code blocks (no live nodes/text)', () => {
    const html = md.renderMarkdown('```html\n<div onclick="x">&amp;</div>\n```');
    const dom = new JSDOM(`<body>${html}</body>`);
    const code = dom.window.document.querySelector('.code-block pre code');
    assert.ok(code, 'code element exists');
    assert.equal(code.textContent, '<div onclick="x">&amp;</div>');
    assert.equal(code.querySelectorAll('div').length, 0, 'code content must not create DOM elements');
  });

  test('renderInline renders inline markdown only', () => {
    const html = md.renderInline('**bold** and `code`');
    assert.match(html, /<strong>bold<\/strong>/);
    assert.match(html, /<code>code<\/code>/);
  });

  test('empty input returns empty string', () => {
    assert.equal(md.renderMarkdown(''), '');
    assert.equal(md.renderInline(''), '');
  });
});

describe('streaming markdown', () => {
  test('splitOpenFence detects an open fence', () => {
    const s = md.splitOpenFence('Intro\n\n```js\nconst a = 1;');
    assert.ok(s);
    assert.equal(s.closed, 'Intro\n');
    assert.equal(s.open, '```js\nconst a = 1;');
  });

  test('splitOpenFence returns null when fences are closed', () => {
    assert.equal(md.splitOpenFence('```js\nx\n```\n\ndone'), null);
    assert.equal(md.splitOpenFence('no code here'), null);
  });

  test('splitOpenFence handles tilde fences and nested backticks', () => {
    assert.ok(md.splitOpenFence('~~~\ncode'));
    assert.equal(md.splitOpenFence('```\ncode\n```'), null);
  });

  test('renderStreamingMarkdown keeps an open fence visible and escaped', () => {
    const html = md.renderStreamingMarkdown('Hello **world**\n\n```python\ndef f():\n  return "<b>"');
    assert.match(html, /<strong>world<\/strong>/);
    assert.match(html, /class="code-block streaming"/);
    assert.match(html, /data-lang="python"/);
    assert.match(html, /streaming/);
    assert.match(html, /&lt;b&gt;/);
    assert.ok(!html.includes('<b>'));
  });

  test('renderStreamingMarkdown behaves like renderMarkdown when no fence is open', () => {
    const html = md.renderStreamingMarkdown('# Hello\n\ntext');
    assert.match(html, /<h1>Hello<\/h1>/);
    assert.ok(!html.includes('streaming'));
  });

  test('escapeHtml escapes special characters', () => {
    assert.equal(md.escapeHtml(`<a href="x">'&'</a>`), '&lt;a href=&quot;x&quot;&gt;&#39;&amp;&#39;&lt;/a&gt;');
  });
});
