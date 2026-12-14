/**
 * Shared browser discovery + launch helpers for the e2e suite and the
 * screenshot script. Works with a local Chromium/Chrome installation or the
 * serverless @sparticuz/chromium binary when present.
 */
import { existsSync } from 'node:fs';
import { spawn } from 'node:child_process';
import path from 'node:path';
import os from 'node:os';

const CANDIDATES = [
  process.env.CHROMIUM_PATH,
  process.env.CHROME_PATH,
  process.env.PUPPETEER_EXECUTABLE_PATH,
  '/usr/bin/google-chrome-stable',
  '/usr/bin/google-chrome',
  '/usr/bin/chromium',
  '/usr/bin/chromium-browser',
  '/snap/bin/chromium',
  '/opt/google/chrome/chrome',
  path.join(os.tmpdir(), 'chromium')
].filter(Boolean);

export function findBrowser() {
  for (const candidate of CANDIDATES) {
    if (existsSync(candidate)) return candidate;
  }
  return null;
}

export function launchArgs(extra = []) {
  // The --no-zygote / --single-process pair is only needed for the stripped
  // @sparticuz/chromium build; full Chrome on CI/GitHub runners is more stable
  // with the normal multi-process model.
  const minimal = process.env.CHROMIUM_MINIMAL_ARGS === '1';
  return [
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-gpu',
    '--disable-dev-shm-usage',
    ...(minimal ? ['--no-zygote', '--single-process'] : []),
    '--disable-features=VizDisplayCompositor',
    '--font-render-hinting=none',
    ...extra
  ];
}

export async function launchBrowser({ width = 1440, height = 900, executablePath } = {}) {
  const { default: puppeteer } = await import('puppeteer-core');
  const exe = executablePath || findBrowser();
  if (!exe) {
    const err = new Error('No Chromium/Chrome binary found');
    err.code = 'NO_BROWSER';
    throw err;
  }
  // 'shell' pairs with the stripped binary (it emits plain --headless); full
  // Chrome wants the normal headless mode.
  const minimal = process.env.CHROMIUM_MINIMAL_ARGS === '1';
  const browser = await puppeteer.launch({
    executablePath: exe,
    headless: minimal ? 'shell' : true,
    args: launchArgs(),
    defaultViewport: { width, height, deviceScaleFactor: 1 }
  });
  return browser;
}

/** Start the app server on an ephemeral port for e2e tests. */
export function startServer(env = {}) {
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, ['index.js'], {
      cwd: path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..'),
      env: { ...process.env, PORT: '0', ...env },
      stdio: ['ignore', 'pipe', 'pipe']
    });
    let out = '';
    const timer = setTimeout(() => reject(new Error(`Server did not start: ${out}`)), 15000);
    child.stdout.on('data', (chunk) => {
      out += chunk;
      const m = out.match(/http:\/\/localhost:(\d+)/);
      if (m) {
        clearTimeout(timer);
        resolve({ child, port: Number(m[1]), url: `http://127.0.0.1:${m[1]}` });
      }
    });
    child.stderr.on('data', (chunk) => { out += chunk; });
    child.on('exit', (code) => {
      if (code !== 0 && !out.includes('running at')) {
        clearTimeout(timer);
        reject(new Error(`Server exited with ${code}: ${out}`));
      }
    });
  });
}
