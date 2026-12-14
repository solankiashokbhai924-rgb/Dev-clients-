import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import {
  uid, clamp, formatCost, formatNumber, truncate, debounce, clone, guessLang
} from '../../client/utils.js';
import { t, setLang, loc, detectLang, LANGS } from '../../client/i18n.js';
import { MODES, MODE_MAP, buildSystemPrompt, QUICK_ACTIONS } from '../../client/modes.js';

describe('utils', () => {
  test('uid produces unique prefixed ids', () => {
    const ids = new Set(Array.from({ length: 50 }, () => uid('chat')));
    assert.equal(ids.size, 50);
    assert.ok([...ids][0].startsWith('chat_'));
  });

  test('clamp bounds values', () => {
    assert.equal(clamp(5, 0, 10), 5);
    assert.equal(clamp(-1, 0, 10), 0);
    assert.equal(clamp(99, 0, 10), 10);
  });

  test('formatCost handles ranges', () => {
    assert.equal(formatCost(0), '$0.00');
    assert.equal(formatCost(null), '—');
    assert.equal(formatCost(undefined), '—');
    assert.equal(formatCost(Number.NaN), '—');
    assert.equal(formatCost(0.123456), '$0.1235');
    assert.match(formatCost(0.0012), /\$0\.001/);
    assert.equal(formatCost(0.00001), '<$0.0001');
  });

  test('formatNumber groups digits', () => {
    assert.equal(formatNumber(1234), '1,234');
    assert.equal(formatNumber(null), '0');
  });

  test('truncate shortens long text with an ellipsis', () => {
    assert.equal(truncate('hello world', 8), 'hello w…');
    assert.equal(truncate('  a\n b  ', 20), 'a b');
    assert.equal(truncate('short', 20), 'short');
  });

  test('debounce delays and passes the latest args', async () => {
    let calls = [];
    const fn = debounce((v) => calls.push(v), 20);
    fn(1); fn(2); fn(3);
    await new Promise((r) => setTimeout(r, 50));
    assert.deepEqual(calls, [3]);
  });

  test('clone deep copies JSON data', () => {
    const a = { x: { y: [1, 2] } };
    const b = clone(a);
    b.x.y.push(3);
    assert.deepEqual(a.x.y, [1, 2]);
  });

  test('guessLang detects common languages', () => {
    assert.equal(guessLang('def f(x):\n    return x'), 'python');
    assert.equal(guessLang('#include <stdio.h>'), 'cpp');
    assert.equal(guessLang('const a = () => 1;'), 'javascript');
    assert.equal(guessLang('SELECT * FROM users'), 'sql');
    assert.equal(guessLang('<!DOCTYPE html><html>'), 'html');
    assert.equal(guessLang('body { color: red; }'), 'css');
    assert.equal(guessLang('just some words'), 'plaintext');
  });
});

describe('i18n', () => {
  test('every key exists in both languages', () => {
    const en = new Set(Object.keys(STRINGS_EN()));
    const gu = new Set(Object.keys(STRINGS_GU()));
    for (const k of en) assert.ok(gu.has(k), `missing gu key: ${k}`);
    for (const k of gu) assert.ok(en.has(k), `missing en key: ${k}`);
  });

  test('t returns translated strings and falls back to English then key', () => {
    assert.equal(t('newChat', 'en'), 'New chat');
    assert.equal(t('newChat', 'gu'), 'નવી ચેટ');
    assert.equal(t('doesNotExist', 'en'), 'doesNotExist');
    assert.equal(t('newChat', 'xx'), 'New chat');
  });

  test('setLang updates the default language', () => {
    setLang('gu');
    assert.equal(t('send'), 'મોકલો');
    setLang('en');
    assert.equal(t('send'), 'Send');
  });

  test('loc resolves localized objects and plain strings', () => {
    assert.equal(loc({ en: 'Hello', gu: 'નમસ્તે' }, 'gu'), 'નમસ્તે');
    assert.equal(loc({ en: 'Hello', gu: 'નમસ્તે' }, 'fr'), 'Hello');
    assert.equal(loc('plain', 'gu'), 'plain');
    assert.equal(loc(null), '');
  });

  test('LANGS lists English and Gujarati', () => {
    assert.deepEqual(LANGS.map((l) => l.id), ['en', 'gu']);
  });

  test('detectLang returns en when navigator is unavailable', () => {
    assert.equal(detectLang(), 'en');
  });
});

describe('modes', () => {
  test('has the six modes including super coder first', () => {
    assert.deepEqual(MODES.map((m) => m.id), ['coder', 'debug', 'architect', 'review', 'teacher', 'general']);
    assert.ok(MODE_MAP.has('coder'));
  });

  test('every mode has localized labels, hints and a system prompt', () => {
    for (const m of MODES) {
      assert.ok(m.systemPrompt.length > 60, m.id);
      for (const lang of ['en', 'gu']) {
        assert.ok(m.label[lang], `${m.id} label ${lang}`);
        assert.ok(m.hint[lang], `${m.id} hint ${lang}`);
      }
    }
  });

  test('buildSystemPrompt composes mode, custom instructions, language and date', () => {
    const p = buildSystemPrompt({ modeId: 'coder', customPrompt: 'Use TypeScript only', language: 'en' });
    assert.match(p, /SUPER CODER/);
    assert.match(p, /Use TypeScript only/);
    assert.match(p, /Current date/);
    assert.ok(!p.includes('Reply in Gujarati'));

    const gu = buildSystemPrompt({ modeId: 'coder', language: 'gu' });
    assert.match(gu, /Reply in Gujarati/);
  });

  test('buildSystemPrompt falls back to coder for unknown mode', () => {
    assert.match(buildSystemPrompt({ modeId: 'nope' }), /SUPER CODER/);
  });

  test('quick actions have bilingual prompts', () => {
    assert.ok(QUICK_ACTIONS.length >= 4);
    for (const qa of QUICK_ACTIONS) {
      assert.ok(qa.prompt.en && qa.prompt.gu);
      assert.ok(qa.label.en && qa.label.gu);
    }
  });
});

/* Read the raw i18n tables by importing the module source (keys are not exported). */
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import path from 'node:path';
const i18nPath = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', '..', 'client', 'i18n.js');
function extractTable(lang) {
  const src = readFileSync(i18nPath, 'utf8');
  const marker = lang === 'en' ? '  en: {' : '  gu: {';
  const start = src.indexOf(marker);
  const end = src.indexOf('\n  }', start);
  const body = src.slice(start, end);
  const keys = [...body.matchAll(/^\s{4}([a-zA-Z0-9_]+):/gm)].map((m) => m[1]);
  return Object.fromEntries(keys.map((k) => [k, true]));
}
function STRINGS_EN() { return extractTable('en'); }
function STRINGS_GU() { return extractTable('gu'); }
