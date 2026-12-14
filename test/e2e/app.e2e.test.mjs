/**
 * End-to-end tests: drive the real built app in headless Chromium.
 * Skipped automatically when no Chromium/Chrome binary is available.
 */
import { test, describe, before, after } from 'node:test';
import assert from 'node:assert/strict';
import { launchBrowser, findBrowser, startServer } from '../helpers/browser.mjs';

// e2e tests drive real streaming with request interception; keep a hard ceiling.
const TEST_TIMEOUT = 45000;

const browserPath = findBrowser();
const skip = browserPath ? false : 'No Chromium/Chrome binary available in this environment';

let server;
let browser;
let page;
const pageErrors = [];

async function freshPage(url) {
  const p = await browser.newPage();
  p.on('pageerror', (e) => pageErrors.push(e.message));
  p.on('console', (m) => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) pageErrors.push(m.text()); });
  await p.goto(url, { waitUntil: 'networkidle0', timeout: 30000 });
  return p;
}


/** Intercept requests to `prefix` with a CORS-aware mock (handles preflight). */
async function installCorsMock(page, prefix, handler) {
  await page.setRequestInterception(true);
  page.on('request', (req) => {
    if (!req.url().startsWith(prefix)) return req.continue();
    const cors = {
      'access-control-allow-origin': '*',
      'access-control-allow-methods': 'POST, OPTIONS',
      'access-control-allow-headers': 'authorization, content-type, x-api-key, anthropic-version, anthropic-dangerous-direct-browser-access, x-goog-api-key'
    };
    if (req.method() === 'OPTIONS') return req.respond({ status: 204, headers: cors, body: '' });
    const r = handler(req);
    return req.respond({ status: r.status, headers: { ...cors, 'content-type': r.contentType }, body: r.body });
  });
}

function settingsFor(provider, extra = {}) {
  return { provider, models: { [provider]: extra.model || '' }, keys: { [provider]: extra.key || 'test-key' }, mode: 'coder', onboarded: true, language: 'en', ...extra.settings };
}

/** Wipe chats/active chat (shared browser localStorage persists across tests). */
async function clearChats(page) {
  await page.evaluate(() => {
    localStorage.removeItem('devclients.chats.v1');
    localStorage.removeItem('devclients.activeChat.v1');
  });
}

describe('DevClients AI e2e', { skip }, () => {
  before(async () => {
    server = await startServer();
    browser = await launchBrowser();
    page = await freshPage(server.url + '/');
  });

  after(async () => {
    if (browser) await browser.close();
    if (server && server.child) server.child.kill('SIGTERM');
  });

  test('loads with no page errors and shows the liquid-glass welcome screen', { timeout: TEST_TIMEOUT }, async () => {
    assert.equal(await page.title(), 'DevClients AI — Liquid-glass super-coding AI');
    assert.equal(await page.$eval('.hero-title', (el) => el.textContent.trim()), 'Super-coding AI, in liquid glass.');
    assert.equal(await page.$$eval('.feature-card', (els) => els.length), 4);
    assert.equal(await page.$eval('#welcome', (el) => el.hidden), false);
    assert.equal(await page.$eval('#messages', (el) => el.hidden), true);
    assert.deepEqual(pageErrors, []);
  });

  test('GLASS: backdrop-filter and translucent glass surfaces are applied', { timeout: TEST_TIMEOUT }, async () => {
    const styles = await page.evaluate(() => {
      const get = (sel) => getComputedStyle(document.querySelector(sel));
      const sidebar = get('.sidebar');
      const topbar = get('.topbar');
      const composer = get('.composer');
      return {
        sidebarBackdrop: sidebar.backdropFilter || sidebar.webkitBackdropFilter,
        topbarBackdrop: topbar.backdropFilter || topbar.webkitBackdropFilter,
        composerBackdrop: composer.backdropFilter || composer.webkitBackdropFilter,
        sidebarBg: sidebar.backgroundImage,
        sidebarRadius: sidebar.borderRadius,
        sidebarBorder: sidebar.borderTopWidth,
        theme: document.documentElement.getAttribute('data-theme'),
        bodyBg: getComputedStyle(document.body).backgroundColor
      };
    });
    assert.match(styles.sidebarBackdrop, /blur/);
    assert.match(styles.topbarBackdrop, /blur/);
    assert.match(styles.composerBackdrop, /blur/);
    assert.match(styles.sidebarBg, /linear-gradient/);
    assert.equal(styles.sidebarRadius, '28px');
    assert.equal(styles.sidebarBorder, '1px');
    assert.equal(styles.theme, 'dark');
  });

  test('GLASS: aurora orbs are animated and fonts are loaded', { timeout: TEST_TIMEOUT }, async () => {
    const info = await page.evaluate(async () => {
      const orb = getComputedStyle(document.querySelector('.orb-1'));
      await Promise.all([
        document.fonts.load('16px "Inter Variable"', 'Hello'),
        document.fonts.load('600 16px "Noto Sans Gujarati"', 'ગુજરાતી')
      ]);
      await document.fonts.ready;
      return {
        orbAnimation: orb.animationName,
        orbCount: document.querySelectorAll('.aurora .orb').length,
        inter: document.fonts.check('16px "Inter Variable"', 'Hello'),
        gujarati: document.fonts.check('600 16px "Noto Sans Gujarati"', 'ગુજરાતી')
      };
    });
    assert.equal(info.orbAnimation, 'drift');
    assert.equal(info.orbCount, 4);
    assert.equal(info.inter, true);
    assert.equal(info.gujarati, true);
  });

  test('demo mode streams a full answer without any API key', { timeout: TEST_TIMEOUT }, async () => {
    await page.click('#demoHeroBtn');
    await page.waitForFunction(() => document.querySelector('#stopBtn').hidden === false, { timeout: 5000 }).catch(() => {});
    // mid-stream snapshot: the streaming caret or dots should appear at some point
    await page.waitForFunction(() => !document.querySelector('#stopBtn').hidden || document.querySelectorAll('.msg-assistant').length > 0, { timeout: 5000 });
    await page.waitForFunction(() => document.querySelector('#stopBtn').hidden === true, { timeout: 30000 });
    await page.waitForFunction(() => document.querySelectorAll('.msg-assistant .msg-meta').length > 0, { timeout: 5000 });

    const chat = await page.evaluate(() => {
      const s = window.__devclients.getState();
      return s.chats[0];
    });
    assert.equal(chat.messages.length, 2);
    assert.equal(chat.messages[0].role, 'user');
    assert.equal(chat.messages[1].role, 'assistant');
    assert.match(chat.messages[1].content, /Demo answer/);
    assert.equal(chat.messages[1].demo, true);

    const rendered = await page.$eval('.msg-assistant .bubble', (el) => ({
      text: el.textContent,
      hasCode: !!el.querySelector('.code-block'),
      hasCopy: !!el.querySelector('[data-code-action="copy"]'),
      hasReasoning: !!el.querySelector('details.reasoning'),
      hasList: !!el.querySelector('ol li')
    }));
    assert.match(rendered.text, /Demo answer/);
    assert.equal(rendered.hasCode, true);
    assert.equal(rendered.hasCopy, true);
    assert.equal(rendered.hasReasoning, true);
    assert.equal(rendered.hasList, true);

    const meta = await page.$eval('.msg-assistant .msg-meta', (el) => el.textContent);
    assert.match(meta, /Demo/);
    assert.match(meta, /tokens/);
  });

  test('chat appears in the sidebar with an auto title and survives reload', { timeout: TEST_TIMEOUT }, async () => {
    const title = await page.$eval('.chat-item.active .chat-item-title', (el) => el.textContent);
    assert.match(title, /sample of Super Coder/);
    await page.reload({ waitUntil: 'networkidle0' });
    await page.waitForSelector('.messages-inner .msg');
    const msgCount = await page.$$eval('.messages-inner .msg', (els) => els.length);
    assert.equal(msgCount, 2);
    const state = await page.evaluate(() => window.__devclients.getState());
    assert.equal(state.chats.length, 1);
  });

  test('code block has syntax highlighting and a working copy action', { timeout: TEST_TIMEOUT }, async () => {
    const highlighted = await page.$$eval('.code-block pre code .hljs-keyword', (els) => els.length);
    assert.ok(highlighted > 0, 'highlight.js should wrap keywords');
    await page.browser().defaultBrowserContext().overridePermissions(server.url, ['clipboard-read', 'clipboard-write', 'clipboard-sanitized-write']);
    await page.click('[data-code-action="copy"]');
    await page.waitForFunction(() => document.querySelector('#toast').textContent === 'Copied!' && document.querySelector('.code-btn span')?.textContent === 'Copied!', { timeout: 5000 });
    const clip = await page.evaluate(() => navigator.clipboard.readText().catch((e) => 'ERR:' + e.message));
    assert.match(clip, /async function buildApp/);
  });

  test('new message via the composer streams a demo-free turn only when a key exists', { timeout: TEST_TIMEOUT }, async () => {
    // Without a key: sending opens settings and shows the no-key toast.
    await page.click('#newChatBtn');
    await page.waitForFunction(() => document.querySelector('#welcome').hidden === false);
    await page.type('#promptInput', 'Hello without a key');
    await page.keyboard.press('Enter');
    await page.waitForFunction(() => document.querySelector('#settingsModal').hidden === false, { timeout: 4000 });
    assert.match(await page.$eval('#toast', (el) => el.textContent), /API key/);
    await page.click('#closeSettingsBtn');
  });

  test('settings: saving an API key stores it only in localStorage and waits for verification', { timeout: TEST_TIMEOUT }, async () => {
    await page.click('#topSettingsBtn');
    await page.waitForFunction(() => !document.querySelector('#settingsModal').hidden);
    await page.type('#apiKeyInput', 'sk-test-1234567890');
    await page.click('#saveSettingsBtn');
    await page.waitForFunction(() => document.querySelector('#settingsModal').hidden);
    const stored = await page.evaluate(() => JSON.parse(localStorage.getItem('devclients.settings.v1')).keys.openai);
    assert.equal(stored, 'sk-test-1234567890');
    // A saved key alone is not "Verified" until a live Test connection succeeds.
    assert.equal(await page.$eval('#verifyPill', (el) => el.dataset.verified), 'false');
    const pillText = await page.$eval('#verifyPill', (el) => el.textContent);
    assert.match(pillText, /Setup/);
    // Verify the key never leaked into the DOM attribute or window state other than the store handle.
    const html = await page.content();
    assert.ok(!html.includes('sk-test-1234567890'), 'API key must not be rendered into the DOM');
  });

  test('Verified AI: Test connection makes a live 1-token request and turns the pill green', { timeout: TEST_TIMEOUT }, async () => {
    let pingBody = null;
    await installCorsMock(page, 'https://api.openai.com/v1/responses', (req) => {
      pingBody = JSON.parse(req.postData());
      return {
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({ id: 'resp_ok', status: 'completed', output: [{ type: 'message', content: [{ type: 'output_text', text: 'OK' }] }] })
      };
    });
    await page.click('#topSettingsBtn');
    await page.waitForFunction(() => !document.querySelector('#settingsModal').hidden);
    const hasKeyTab = await page.$eval('#apiKeyInput', (el) => el.value === 'sk-test-1234567890');
    assert.ok(hasKeyTab, 'saved key should be pre-filled in the connection tab');
    await page.click('#testConnBtn');
    await page.waitForFunction(() => document.querySelector('#testConnResult').classList.contains('ok'), { timeout: 10000 });
    assert.match(await page.$eval('#testConnResult', (el) => el.textContent), /ms/);
    assert.equal(pingBody.stream, false);
    assert.equal(pingBody.max_output_tokens, 8);
    await page.click('#closeSettingsBtn');
    await page.waitForFunction(() => document.querySelector('#verifyPill').dataset.verified === 'true');
    assert.match(await page.$eval('#verifyPill', (el) => el.textContent), /Verified/);
    // Verification is remembered in localStorage, scoped to the key fingerprint (not the raw key).
    const verifyState = await page.evaluate(() => JSON.parse(localStorage.getItem('devclients.settings.v1')).verified.openai);
    assert.equal(verifyState.ok, true);
    assert.ok(!JSON.stringify(verifyState).includes('sk-test-1234567890'));
    await page.reload({ waitUntil: 'networkidle0' });
    assert.equal(await page.$eval('#verifyPill', (el) => el.dataset.verified), 'true');
  });

  test('model picker lists all providers and models, and switching updates the top bar', { timeout: TEST_TIMEOUT }, async () => {
    await page.click('#modelBtn');
    await page.waitForFunction(() => !document.querySelector('#modelMenu').hidden);
    const items = await page.$$eval('#modelMenu .dd-item[data-model-id]', (els) => els.map((e) => `${e.dataset.providerId}/${e.dataset.modelId}`));
    assert.ok(items.includes('openai/gpt-6.3-astra'));
    assert.ok(items.includes('openai/gpt-6.2-sol'));
    assert.ok(items.includes('anthropic/claude-sonnet-5-5'));
    assert.ok(items.includes('gemini/gemini-4-neon'));
    assert.ok(items.includes('custom/qwen3:8b'));
    assert.equal(items.length, 4 + 4 + 4 + 2);
    await page.click('#modelMenu .dd-item[data-provider-id="anthropic"][data-model-id="claude-opus-5-5"]');
    await page.waitForFunction(() => document.querySelector('#modelBtnLabel').textContent === 'Claude Opus 5.5');
    assert.equal(await page.$eval('#providerBtnLabel', (el) => el.textContent), 'Anthropic');
    const settings = await page.evaluate(() => window.__devclients.getState().settings);
    assert.equal(settings.provider, 'anthropic');
    assert.equal(settings.models.anthropic, 'claude-opus-5-5');
  });

  test('mode picker switches assistant mode', { timeout: TEST_TIMEOUT }, async () => {
    await page.click('#modeBtn');
    await page.waitForFunction(() => !document.querySelector('#modeMenu').hidden);
    const modes = await page.$$eval('#modeMenu .dd-item', (els) => els.map((e) => e.dataset.modeId));
    assert.deepEqual(modes, ['coder', 'debug', 'architect', 'review', 'teacher', 'general']);
    await page.click('#modeMenu .dd-item[data-mode-id="debug"]');
    await page.waitForFunction(() => document.querySelector('#modeLabel').textContent === 'Debugger');
    assert.equal(await page.evaluate(() => window.__devclients.getState().settings.mode), 'debug');
  });

  test('language toggle switches the whole interface to Gujarati and back', { timeout: TEST_TIMEOUT }, async () => {
    await page.click('#langToggle');
    await page.waitForFunction(() => document.documentElement.lang === 'gu');
    assert.equal(await page.$eval('#newChatBtn span:last-child', (el) => el.textContent), 'નવી ચેટ');
    assert.match(await page.$eval('.hero-title', (el) => el.textContent), /લિક્વિડ/);
    assert.equal(await page.$eval('#promptInput', (el) => el.getAttribute('placeholder')).then((p) => /કંઈ પણ પૂછો/.test(p)), true);
    await page.click('#langToggle');
    await page.waitForFunction(() => document.documentElement.lang === 'en');
    assert.equal(await page.$eval('.hero-title', (el) => el.textContent.trim()), 'Super-coding AI, in liquid glass.');
  });

  test('theme switching changes CSS variables and persists', { timeout: TEST_TIMEOUT }, async () => {
    await page.click('#topSettingsBtn');
    await page.waitForFunction(() => !document.querySelector('#settingsModal').hidden);
    await page.click('.tab[data-tab="appearance"]');
    await page.click('#themeSeg [data-theme-choice="light"]');
    await page.waitForFunction(() => document.documentElement.getAttribute('data-theme') === 'light');
    const bg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    assert.equal(bg, 'rgb(238, 242, 251)');
    await page.click('#themeSeg [data-theme-choice="dark"]');
    await page.waitForFunction(() => document.documentElement.getAttribute('data-theme') === 'dark');
    await page.click('#closeSettingsBtn');
    assert.equal(await page.evaluate(() => window.__devclients.getState().settings.theme), 'dark');
  });

  test('search filters chats and delete removes them', { timeout: TEST_TIMEOUT }, async () => {
    const totalBefore = await page.$$eval('.chat-item', (els) => els.length);
    assert.ok(totalBefore >= 2, `expected at least 2 chats before filtering, saw ${totalBefore}`);
    await page.type('#searchInput', 'zzz-no-match');
    await page.waitForFunction(() => document.querySelectorAll('.chat-item').length === 0 && document.querySelector('.chat-empty') !== null, { timeout: 5000 });
    await page.$eval('#searchInput', (input) => { input.value = ''; input.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.waitForFunction((n) => document.querySelectorAll('.chat-item').length === n, { timeout: 5000 }, totalBefore);
    await page.type('#searchInput', 'without a key');
    await page.waitForFunction(() => document.querySelectorAll('.chat-item').length === 1, { timeout: 5000 });
    await page.$eval('#searchInput', (input) => { input.value = ''; input.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.waitForFunction((n) => document.querySelectorAll('.chat-item').length === n, { timeout: 5000 }, totalBefore);
    page.once('dialog', (d) => d.accept());
    await page.click('.chat-item [data-action="delete-chat"]');
    await page.waitForFunction((n) => document.querySelectorAll('.chat-item').length === n - 1, { timeout: 5000 }, totalBefore);
  });

  test('mobile layout hides the sidebar behind a drawer that opens and closes', { timeout: TEST_TIMEOUT }, async () => {
    await page.setViewport({ width: 390, height: 844, deviceScaleFactor: 1 });
    await page.waitForFunction(() => getComputedStyle(document.querySelector('#menuBtn')).display !== 'none');
    // Wait for the slide-out transition to finish.
    await page.waitForFunction(() => document.querySelector('#sidebar').getBoundingClientRect().right <= 0, { timeout: 5000 });
    await page.click('#menuBtn');
    await page.waitForFunction(() => document.querySelector('#sidebar').classList.contains('open') && document.querySelector('#sidebar').getBoundingClientRect().left >= 0, { timeout: 5000 });
    assert.equal(await page.$eval('#sidebarBackdrop', (el) => el.hidden), false);
    await page.click('#sidebarClose');
    await page.waitForFunction(() => !document.querySelector('#sidebar').classList.contains('open') && document.querySelector('#sidebar').getBoundingClientRect().right <= 0, { timeout: 5000 });
    assert.equal(await page.$eval('#sidebarBackdrop', (el) => el.hidden), true);
    await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 });
  });

  test('real streaming path: mocked OpenAI Responses SSE renders text, reasoning and usage', { timeout: TEST_TIMEOUT }, async () => {
    // Route api.openai.com to a local SSE fixture via request interception.
    const newPage = await freshPage(server.url + '/');
    const sse = (event, data) => `event: ${event}\ndata: ${JSON.stringify(data)}\n\n`;
    const body = [
      sse('response.reasoning_summary_text.delta', { delta: 'Planning the answer.' }),
      sse('response.output_text.delta', { delta: 'Hello ' }),
      sse('response.output_text.delta', { delta: 'from **mock**\n\n```js\nconst a = 1;\n```\n\nDone.' }),
      sse('response.completed', { response: { usage: { input_tokens: 120, output_tokens: 30 } } })
    ].join('');
    let captured = null;
    await installCorsMock(newPage, 'https://api.openai.com/v1/responses', (req) => {
      captured = { url: req.url(), headers: req.headers(), body: JSON.parse(req.postData()) };
      return { status: 200, contentType: 'text/event-stream', body };
    });
    await clearChats(newPage);
    await newPage.evaluate(() => {
      const s = JSON.parse(localStorage.getItem('devclients.settings.v1') || '{}');
      s.provider = 'openai';
      s.models = { ...(s.models || {}), openai: 'gpt-6.2-sol' };
      s.keys = { ...(s.keys || {}), openai: 'sk-test-key' };
      s.mode = 'coder';
      s.onboarded = true;
      s.language = 'en';
      localStorage.setItem('devclients.settings.v1', JSON.stringify(s));
    });
    await newPage.reload({ waitUntil: 'networkidle0' });
    await newPage.type('#promptInput', 'Say hello');
    await newPage.keyboard.press('Enter');
    await newPage.waitForFunction(() => document.querySelector('#stopBtn').hidden === true && document.querySelectorAll('.msg-assistant').length === 1 && document.querySelector('.msg-assistant .code-block'), { timeout: 15000 });

    const msg = await newPage.evaluate(() => window.__devclients.getState().chats[0].messages[1]);
    assert.equal(msg.content, 'Hello from **mock**\n\n```js\nconst a = 1;\n```\n\nDone.');
    assert.equal(msg.reasoning, 'Planning the answer.');
    assert.equal(msg.usage.input, 120);
    assert.equal(msg.usage.output, 30);
    assert.equal(msg.usage.estimated, false);
    assert.ok(Math.abs(msg.cost - (120 / 1e6 * 2 + 30 / 1e6 * 10)) < 1e-12);
    assert.match(await newPage.$eval('.msg-assistant .msg-meta', (el) => el.textContent), /cost/);

    // Verify the request the app made.
    assert.ok(captured, 'request was intercepted');
    assert.equal(captured.headers.authorization, 'Bearer sk-test-key');
    assert.equal(captured.body.model, 'gpt-6.2-sol');
    assert.equal(captured.body.stream, true);
    assert.match(captured.body.instructions, /SUPER CODER/);
    assert.deepEqual(captured.body.input, [{ role: 'user', content: 'Say hello' }]);
    await newPage.close();
  });

  test('provider error responses are shown as retryable error cards', { timeout: TEST_TIMEOUT }, async () => {
    const newPage = await freshPage(server.url + '/');
    await installCorsMock(newPage, 'https://api.openai.com/v1/responses', () => ({
      status: 401,
      contentType: 'application/json',
      body: JSON.stringify({ error: { message: 'Incorrect API key provided' } })
    }));
    await clearChats(newPage);
    await newPage.evaluate(() => {
      const s = JSON.parse(localStorage.getItem('devclients.settings.v1') || '{}');
      s.provider = 'openai';
      s.keys = { openai: 'sk-wrong' };
      s.models = { openai: 'gpt-6.2-sol' };
      s.onboarded = true;
      localStorage.setItem('devclients.settings.v1', JSON.stringify(s));
    });
    await newPage.reload({ waitUntil: 'networkidle0' });
    await newPage.type('#promptInput', 'Trigger an error');
    await newPage.keyboard.press('Enter');
    await newPage.waitForSelector('.error-card', { timeout: 10000 });
    const errText = await newPage.$eval('.error-card', (el) => el.textContent);
    assert.match(errText, /Incorrect API key provided/);
    assert.match(errText, /\(HTTP 401\)/);
    assert.ok(await newPage.$('.error-card [data-action="retry"]'));
    await newPage.close();
  });

  test('real streaming path: mocked Anthropic Messages SSE (browser CORS header required)', { timeout: TEST_TIMEOUT }, async () => {
    const newPage = await freshPage(server.url + '/');
    const sse = (event, data) => `event: ${event}\ndata: ${JSON.stringify(data)}\n\n`;
    const body = [
      sse('message_start', { type: 'message_start', message: { usage: { input_tokens: 40, output_tokens: 1 } } }),
      sse('content_block_delta', { type: 'content_block_delta', delta: { type: 'thinking_delta', thinking: 'Let me think.' } }),
      sse('content_block_delta', { type: 'content_block_delta', delta: { type: 'text_delta', text: 'Claude says ' } }),
      sse('content_block_delta', { type: 'content_block_delta', delta: { type: 'text_delta', text: 'hello.' } }),
      sse('message_delta', { type: 'message_delta', delta: { stop_reason: 'end_turn' }, usage: { output_tokens: 12 } }),
      sse('message_stop', { type: 'message_stop' })
    ].join('');
    let captured = null;
    await installCorsMock(newPage, 'https://api.anthropic.com/v1/messages', (req) => {
      captured = { headers: req.headers(), body: JSON.parse(req.postData()) };
      return { status: 200, contentType: 'text/event-stream', body };
    });
    await clearChats(newPage);
    await newPage.evaluate((s) => {
      localStorage.setItem('devclients.settings.v1', JSON.stringify(s));
    }, settingsFor('anthropic', { model: 'claude-sonnet-5-5', key: 'sk-ant-test' }));
    await newPage.reload({ waitUntil: 'networkidle0' });
    await newPage.type('#promptInput', 'Hi Claude');
    await newPage.keyboard.press('Enter');
    await newPage.waitForFunction(() => document.querySelector('#stopBtn').hidden === true && document.querySelectorAll('.msg-assistant').length === 1 && /Claude says hello\./.test(document.querySelector('.msg-assistant .msg-content')?.textContent || ''), { timeout: 15000 });
    const msg = await newPage.evaluate(() => window.__devclients.getState().chats[0].messages[1]);
    assert.equal(msg.content, 'Claude says hello.');
    assert.equal(msg.reasoning, 'Let me think.');
    assert.equal(msg.usage.input, 40, 'input tokens from message_start must not be zeroed by message_delta');
    assert.equal(msg.usage.output, 12);
    assert.ok(captured.headers['anthropic-dangerous-direct-browser-access'] === 'true');
    assert.equal(captured.headers['x-api-key'], 'sk-ant-test');
    assert.equal(captured.headers['anthropic-version'], '2023-06-01');
    assert.equal(captured.body.model, 'claude-sonnet-5-5');
    assert.equal(captured.body.stream, true);
    assert.match(captured.body.system, /SUPER CODER/);
    await newPage.close();
  });

  test('real streaming path: mocked Gemini streamGenerateContent SSE', { timeout: TEST_TIMEOUT }, async () => {
    const newPage = await freshPage(server.url + '/');
    const sse = (d) => `data: ${JSON.stringify(d)}\n\n`;
    const body = [
      sse({ candidates: [{ content: { parts: [{ text: 'Gemini ' }] } }] }),
      sse({ candidates: [{ content: { parts: [{ text: 'replies.' }] }, finishReason: 'STOP' }], usageMetadata: { promptTokenCount: 10, candidatesTokenCount: 5 } })
    ].join('');
    let captured = null;
    await installCorsMock(newPage, 'https://generativelanguage.googleapis.com/v1beta/models/', (req) => {
      captured = { url: req.url(), headers: req.headers(), body: JSON.parse(req.postData()) };
      return { status: 200, contentType: 'text/event-stream', body };
    });
    await clearChats(newPage);
    await newPage.evaluate((s) => {
      localStorage.setItem('devclients.settings.v1', JSON.stringify(s));
    }, settingsFor('gemini', { model: 'gemini-4-hydrogen', key: 'AIza-test' }));
    await newPage.reload({ waitUntil: 'networkidle0' });
    await newPage.type('#promptInput', 'Hi Gemini');
    await newPage.keyboard.press('Enter');
    await newPage.waitForFunction(() => document.querySelector('#stopBtn').hidden === true && document.querySelectorAll('.msg-assistant').length === 1 && /Gemini replies\./.test(document.querySelector('.msg-assistant .msg-content')?.textContent || ''), { timeout: 15000 });
    const msg = await newPage.evaluate(() => window.__devclients.getState().chats[0].messages[1]);
    assert.equal(msg.content, 'Gemini replies.');
    assert.equal(msg.usage.input, 10);
    assert.equal(msg.usage.output, 5);
    assert.ok(captured.url.includes('/models/gemini-4-hydrogen:streamGenerateContent?alt=sse'));
    assert.ok(!captured.url.includes('AIza-test'), 'key must travel in the header, not the URL');
    assert.equal(captured.headers['x-goog-api-key'], 'AIza-test');
    assert.equal(captured.body.contents[0].parts[0].text, 'Hi Gemini');
    assert.match(captured.body.systemInstruction.parts[0].text, /SUPER CODER/);
    await newPage.close();
  });

  test('custom OpenAI-compatible endpoint streams chat completions from a local mock', { timeout: TEST_TIMEOUT }, async () => {
    const http = await import('node:http');
    const mock = http.createServer((req, res) => {
      let raw = '';
      req.on('data', (c) => { raw += c; });
      req.on('end', () => {
        res.writeHead(200, {
          'content-type': 'text/event-stream',
          'access-control-allow-origin': '*',
          'access-control-allow-headers': '*'
        });
        res.write(`data: ${JSON.stringify({ choices: [{ delta: { content: 'Local ' } }] })}\n\n`);
        res.write(`data: ${JSON.stringify({ choices: [{ delta: { content: 'model OK' }, finish_reason: 'stop' }], usage: { prompt_tokens: 7, completion_tokens: 3 } })}\n\n`);
        res.write('data: [DONE]\n\n');
        res.end();
      });
    });
    await new Promise((r) => mock.listen(0, '127.0.0.1', r));
    const baseUrl = `http://127.0.0.1:${mock.address().port}/v1`;
    const newPage = await freshPage(server.url + '/');
    await clearChats(newPage);
    await newPage.evaluate((s) => localStorage.setItem('devclients.settings.v1', JSON.stringify(s)), settingsFor('custom', { model: 'my-local-model', key: '', settings: { customBaseUrl: baseUrl } }));
    await newPage.reload({ waitUntil: 'networkidle0', timeout: 20000 });
    await newPage.type('#promptInput', 'Hi local model');
    await newPage.keyboard.press('Enter');
    try {
      await newPage.waitForFunction(() => document.querySelector('#stopBtn').hidden === true && document.querySelectorAll('.msg-assistant').length === 1 && /Local model OK/.test(document.querySelector('.msg-assistant .msg-content')?.textContent || ''), { timeout: 15000 });
    } catch (err) {
      const dump = await newPage.evaluate(() => ({
        chats: window.__devclients.getState().chats.map((c) => c.messages.map((m) => ({ role: m.role, content: m.content, error: m.error }))),
        active: window.__devclients.getState().activeChatId,
        stopHidden: document.querySelector('#stopBtn').hidden,
        assis: document.querySelectorAll('.msg-assistant').length,
        bubble: document.querySelector('.msg-assistant .bubble')?.textContent
      }));
      throw new Error(`custom provider stream did not render: ${JSON.stringify(dump)}`);
    }
    const msg = await newPage.evaluate(() => window.__devclients.getState().chats[0].messages[1]);
    assert.equal(msg.content, 'Local model OK');
    assert.equal(msg.usage.input, 7);
    assert.equal(msg.usage.output, 3);
    assert.equal(msg.cost, null);
    await newPage.close();
    await new Promise((r) => { mock.close(r); setTimeout(r, 1500); });
  });
});
