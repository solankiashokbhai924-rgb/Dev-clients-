#!/usr/bin/env node
/**
 * Capture the README screenshots of DevClients AI into docs/screenshots/.
 *
 * Usage:
 *   npm run build && npm run screenshots
 *
 * Needs a local Chromium/Chrome. Set CHROMIUM_PATH if it is not in a standard
 * location (see test/helpers/browser.mjs for the candidate list). The script
 * starts the app on an ephemeral port and drives the keyless demo mode, so no
 * API keys are required.
 */
import { mkdir } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { findBrowser, launchBrowser, startServer } from '../test/helpers/browser.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const outDir = path.join(root, 'docs', 'screenshots');

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

async function setSettings(page, patch) {
  await page.evaluate((patch) => {
    const key = 'devclients.settings.v1';
    const current = JSON.parse(localStorage.getItem(key) || '{}');
    localStorage.setItem(key, JSON.stringify({ ...current, ...patch }));
  }, patch);
}

async function open(page, url) {
  await page.goto(url, { waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
}

async function main() {
  if (!findBrowser()) {
    console.error('No Chromium/Chrome found. Set CHROMIUM_PATH to the binary and re-run.');
    process.exit(1);
  }
  await mkdir(outDir, { recursive: true });

  const server = await startServer();
  const browser = await launchBrowser({ width: 1440, height: 900 });
  const page = await browser.newPage();
  await page.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1 })

  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  page.on('console', (m) => m.type() === 'error' && errors.push(m.text()));

  // 1. Welcome screen, dark theme (default)
  await open(page, server.url + '/');
  await setSettings(page, { theme: 'dark', language: 'en' });
  await page.reload({ waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await wait(900); // aurora animation
  await page.screenshot({ path: path.join(outDir, 'welcome-dark.png') });

  // 2. Welcome screen, light theme
  await setSettings(page, { theme: 'light' });
  await page.reload({ waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await wait(500);
  await page.screenshot({ path: path.join(outDir, 'welcome-light.png') });

  // 3. Demo conversation (code block + reasoning + usage)
  await setSettings(page, { theme: 'dark' });
  await page.reload({ waitUntil: 'networkidle0' });
  await page.click('#demoHeroBtn');
  await page.waitForFunction(
    () => {
      const btn = document.querySelector('#stopBtn');
      const msg = document.querySelector('.msg.msg-assistant');
      return btn && btn.hidden === true && msg && msg.querySelector('.code-block');
    },
    { timeout: 30000 }
  );
  await wait(400);
  await page.screenshot({ path: path.join(outDir, 'chat-dark.png') });

  // 4. Settings dialog
  await page.click('#topSettingsBtn');
  await page.waitForSelector('#settingsModal:not([hidden])', { timeout: 5000 });
  await wait(500);
  await page.screenshot({ path: path.join(outDir, 'settings.png') });
  await page.keyboard.press('Escape');

  // 5. Gujarati interface
  await page.evaluate(() => localStorage.setItem('devclients.settings.v1', JSON.stringify({ ...JSON.parse(localStorage.getItem('devclients.settings.v1') || '{}'), theme: 'dark', language: 'gu' })));
  await page.evaluate(() => localStorage.removeItem('devclients.chats.v1'));
  await page.reload({ waitUntil: 'networkidle0' });
  await page.evaluate(() => document.fonts.ready);
  await wait(700);
  await page.screenshot({ path: path.join(outDir, 'welcome-gujarati.png') });

  // 6. Mobile viewport
  await setSettings(page, { language: 'en', theme: 'dark' });
  const mobile = await browser.newPage();
  await mobile.setViewport({ width: 390, height: 844, deviceScaleFactor: 1, isMobile: true });
  await open(mobile, server.url + '/');
  await setSettings(mobile, { theme: 'dark', language: 'en' });
  await mobile.reload({ waitUntil: 'networkidle0' });
  await mobile.evaluate(() => document.fonts.ready);
  await wait(700);
  await mobile.screenshot({ path: path.join(outDir, 'mobile-dark.png') });
  await mobile.close();

  await browser.close();
  server.child.kill();

  if (errors.length) {
    console.error('Page errors during capture:\n' + errors.join('\n'));
    process.exit(1);
  }
  console.log('Screenshots written to docs/screenshots/');
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
