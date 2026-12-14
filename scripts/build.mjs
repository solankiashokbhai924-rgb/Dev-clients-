import { build } from 'esbuild';
import { cp, mkdir, rm, readdir, stat, writeFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const clientDir = path.join(root, 'client');
const publicDir = path.join(root, 'public');

const FONT_FILES = [
  ['@fontsource-variable/inter/files/inter-latin-wght-normal.woff2', 'inter-latin-wght-normal.woff2'],
  ['@fontsource/noto-sans-gujarati/files/noto-sans-gujarati-gujarati-400-normal.woff2', 'noto-sans-gujarati-gujarati-400-normal.woff2'],
  ['@fontsource/noto-sans-gujarati/files/noto-sans-gujarati-gujarati-600-normal.woff2', 'noto-sans-gujarati-gujarati-600-normal.woff2'],
  ['@fontsource/noto-sans-gujarati/files/noto-sans-gujarati-gujarati-700-normal.woff2', 'noto-sans-gujarati-gujarati-700-normal.woff2']
];

async function main() {
  const started = Date.now();
  await rm(publicDir, { recursive: true, force: true });
  await mkdir(path.join(publicDir, 'assets'), { recursive: true });
  await mkdir(path.join(publicDir, 'fonts'), { recursive: true });

  // 1) Bundle the browser app (ESM) — includes marked, DOMPurify, highlight.js.
  const result = await build({
    entryPoints: [path.join(clientDir, 'app.js')],
    bundle: true,
    format: 'esm',
    target: ['es2020', 'safari15', 'chrome100', 'firefox100'],
    minify: true,
    sourcemap: false,
    legalComments: 'none',
    outfile: path.join(publicDir, 'app.js'),
    logLevel: 'info'
  });
  if (result.errors.length) throw new Error('esbuild failed');

  // 2) Copy static files.
  await cp(path.join(clientDir, 'index.html'), path.join(publicDir, 'index.html'));
  await cp(path.join(clientDir, 'styles.css'), path.join(publicDir, 'styles.css'));
  if (existsSync(path.join(clientDir, 'assets'))) {
    await cp(path.join(clientDir, 'assets'), path.join(publicDir, 'assets'), { recursive: true });
  }

  // 3) Fonts.
  for (const [from, to] of FONT_FILES) {
    const src = path.join(root, 'node_modules', from);
    if (existsSync(src)) await cp(src, path.join(publicDir, 'fonts', to));
    else console.warn(`[build] font not found: ${from}`);
  }

  // 4) Fallback assets if the client dir doesn't provide them.
  const faviconPath = path.join(publicDir, 'assets', 'favicon.svg');
  if (!existsSync(faviconPath)) {
    await writeFile(faviconPath, FAVICON_SVG);
  }
  if (!existsSync(path.join(publicDir, 'manifest.webmanifest'))) {
    await writeFile(path.join(publicDir, 'manifest.webmanifest'), JSON.stringify(MANIFEST, null, 2));
  }
  if (!existsSync(path.join(publicDir, 'robots.txt'))) {
    await writeFile(path.join(publicDir, 'robots.txt'), 'User-agent: *\nAllow: /\n');
  }
  if (!existsSync(path.join(publicDir, '.nojekyll'))) {
    await writeFile(path.join(publicDir, '.nojekyll'), '');
  }

  const files = await readdir(publicDir);
  let total = 0;
  for (const f of files) {
    const st = await stat(path.join(publicDir, f));
    if (st.isFile()) total += st.size;
  }
  console.log(`[build] public/ ready in ${Date.now() - started}ms — ${files.length} entries, ${(total / 1024).toFixed(1)} KB`);
}

const FAVICON_SVG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#8b5cff"/>
      <stop offset=".5" stop-color="#3fa9ff"/>
      <stop offset="1" stop-color="#2de2c4"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="44" height="44" rx="14" fill="url(#g)"/>
  <path d="M17 17l-6 7 6 7M31 17l6 7-6 7M26 14l-4 20" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
</svg>
`;

const MANIFEST = {
  name: 'DevClients AI',
  short_name: 'DevClients',
  description: 'Liquid-glass, bring-your-own-key AI & super-coding workspace.',
  start_url: './',
  display: 'standalone',
  background_color: '#070a17',
  theme_color: '#0b1020',
  icons: [
    { src: 'assets/favicon.svg', sizes: 'any', type: 'image/svg+xml', purpose: 'any' }
  ]
};

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
