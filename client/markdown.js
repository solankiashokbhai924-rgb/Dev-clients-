import { Marked } from 'marked';
import createDOMPurify from 'dompurify';
import hljs from 'highlight.js/lib/core';
import javascript from 'highlight.js/lib/languages/javascript';
import typescript from 'highlight.js/lib/languages/typescript';
import python from 'highlight.js/lib/languages/python';
import bash from 'highlight.js/lib/languages/bash';
import json from 'highlight.js/lib/languages/json';
import xml from 'highlight.js/lib/languages/xml';
import css from 'highlight.js/lib/languages/css';
import sql from 'highlight.js/lib/languages/sql';
import java from 'highlight.js/lib/languages/java';
import c from 'highlight.js/lib/languages/c';
import cpp from 'highlight.js/lib/languages/cpp';
import csharp from 'highlight.js/lib/languages/csharp';
import go from 'highlight.js/lib/languages/go';
import rust from 'highlight.js/lib/languages/rust';
import php from 'highlight.js/lib/languages/php';
import yaml from 'highlight.js/lib/languages/yaml';
import markdown from 'highlight.js/lib/languages/markdown';
import diff from 'highlight.js/lib/languages/diff';
import kotlin from 'highlight.js/lib/languages/kotlin';
import swift from 'highlight.js/lib/languages/swift';
import ruby from 'highlight.js/lib/languages/ruby';
import plaintext from 'highlight.js/lib/languages/plaintext';
import { guessLang } from './utils.js';
import { icon } from './icons.js';

const LANGS = {
  javascript, js: javascript, jsx: javascript, typescript, ts: typescript, tsx: typescript,
  python, py: python, bash, sh: bash, shell: bash, zsh: bash, json, xml, html: xml, svg: xml,
  css, scss: css, sql, java, c, h: c, cpp, 'c++': cpp, csharp, cs: csharp, go, golang: go,
  rust, rs: rust, php, yaml, yml: yaml, markdown, md: markdown, diff, kotlin, kt: kotlin,
  swift, ruby, rb: ruby, plaintext, text: plaintext, txt: plaintext
};

const purify = typeof window !== 'undefined' ? createDOMPurify(window) : null;
if (purify && typeof purify.addHook === 'function') {
  // Ensure every link opens in a new tab safely, even ones added by plugins.
  purify.addHook('afterSanitizeAttributes', (node) => {
    if (node && node.tagName === 'A') {
      node.setAttribute('target', '_blank');
      node.setAttribute('rel', 'noopener noreferrer nofollow');
    }
  });
}

let registered = false;
function ensureRegistered() {
  if (registered) return;
  for (const [name, lang] of Object.entries(LANGS)) hljs.registerLanguage(name, lang);
  registered = true;
}

export function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

let markedInstance = null;
function getMarked() {
  if (markedInstance) return markedInstance;
  ensureRegistered();
  const m = new Marked({ gfm: true, breaks: true });
  m.use({
    renderer: {
      code({ text, lang }) {
        const cleanLang = String(lang || '').trim().split(/\s+/)[0].toLowerCase();
        const langName = cleanLang && hljs.getLanguage(cleanLang) ? cleanLang : guessLang(text);
        let highlighted = escapeHtml(text);
        try {
          if (langName !== 'plaintext' && hljs.getLanguage(langName)) {
            highlighted = hljs.highlight(text, { language: langName, ignoreIllegals: true }).value;
          }
        } catch { /* fall back to escaped text */ }
        const label = langName || 'code';
        return (
          `<div class="code-block" data-lang="${escapeHtml(label)}">` +
            `<div class="code-head">` +
              `<span class="code-lang">${escapeHtml(label)}</span>` +
              `<div class="code-actions">` +
                `<button type="button" class="code-btn" data-code-action="copy" aria-label="Copy code" title="Copy code">${icon('copy', { size: 13 })}<span>Copy</span></button>` +
                `<button type="button" class="code-btn" data-code-action="download" aria-label="Download code" title="Download code">${icon('download', { size: 13 })}</button>` +
              `</div>` +
            `</div>` +
            `<pre><code class="hljs language-${escapeHtml(label)}">${highlighted}</code></pre>` +
          `</div>`
        );
      },
      link({ href, title, tokens }) {
        const text = this.parser.parseInline(tokens);
        const safeHref = String(href || '').replace(/javascript:/gi, '');
        return `<a href="${escapeHtml(safeHref)}" target="_blank" rel="noopener noreferrer nofollow"${title ? ` title="${escapeHtml(title)}"` : ''}>${text}</a>`;
      }
    }
  });
  markedInstance = m;
  return m;
}

const PURIFY_CONFIG = {
  ADD_ATTR: ['target', 'rel', 'data-lang', 'data-code-action'],
  FORBID_TAGS: ['style', 'iframe', 'form', 'input', 'textarea', 'select', 'object', 'embed', 'base', 'meta'],
  FORBID_ATTR: ['style', 'onerror', 'onload', 'onclick', 'onmouseover', 'srcdoc']
};

function sanitize(html) {
  if (!purify) return escapeHtml(html);
  return purify.sanitize(html, PURIFY_CONFIG);
}

/** Render markdown to sanitized HTML. */
export function renderMarkdown(md) {
  if (!md) return '';
  const raw = getMarked().parse(String(md), { async: false });
  return sanitize(raw);
}

/** Render inline-only markdown (for chat titles etc.). */
export function renderInline(md) {
  if (!md) return '';
  const raw = getMarked().parseInline(String(md));
  return sanitize(raw);
}

/**
 * Split a message that may still be streaming into { closed, open } so we can
 * render completed markdown and keep the open fence as plain text.
 * Returns null when no fence is open.
 */
export function splitOpenFence(md) {
  const lines = String(md || '').split('\n');
  let openAt = -1;
  let fenceChar = '';
  for (let i = 0; i < lines.length; i++) {
    const m = lines[i].match(/^\s*(`{3,}|~{3,})/);
    if (!m) continue;
    if (openAt === -1) {
      openAt = i;
      fenceChar = m[1][0];
    } else if (m[1][0] === fenceChar) {
      openAt = -1;
    }
  }
  if (openAt === -1) return null;
  return {
    closed: lines.slice(0, openAt).join('\n'),
    open: lines.slice(openAt).join('\n')
  };
}

/**
 * Progressive renderer for streaming messages: throttles DOM updates and
 * keeps an unterminated code fence readable while tokens arrive.
 */
export function renderStreamingMarkdown(md) {
  const split = splitOpenFence(md);
  if (!split) return renderMarkdown(md);
  const closedHtml = renderMarkdown(split.closed);
  const openLines = split.open.split('\n');
  const m = openLines[0].match(/^\s*(`{3,}|~{3,})([^\n]*)$/);
  const label = m ? (m[2].trim().split(/\s+/)[0] || 'code') : 'code';
  const codeText = openLines.slice(1).join('\n');
  return (
    `${closedHtml}<div class="code-block streaming" data-lang="${escapeHtml(label)}">` +
    `<div class="code-head"><span class="code-lang">${escapeHtml(label)}</span>` +
    `<span class="code-streaming-dot">${icon('zap', { size: 12 })} streaming</span></div>` +
    `<pre><code class="hljs">${escapeHtml(codeText)}</code></pre></div>`
  );
}

export { hljs };
