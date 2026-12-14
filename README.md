# DevClients AI — Liquid-glass super-coding AI

> A high-powered, **bring-your-own-key (BYOK)** AI workspace with a ChatGPT / Claude-style
> liquid-glass interface, **Verified AI** connection checks and **Super Coder** modes that can
> build, debug, review and ship complete apps.
>
> **EN** below · **[ગુજરાતી વર્ણન જુઓ ⬇](#-ગુજરાતી-મા)** · Live demo: https://solankiashokbhai924-rgb.github.io/Dev-clients-/

![DevClients AI — welcome screen](docs/screenshots/welcome-dark.png)

---

## ✨ What it does

| | |
|---|---|
| **4 providers, one workspace** | OpenAI (Responses API), Anthropic Claude (Messages API), Google Gemini (`streamGenerateContent`) and any OpenAI-compatible endpoint — Ollama, LM Studio, vLLM, OpenRouter, Groq, local models. |
| **Liquid glass UI** | Frosted-glass panels (`backdrop-filter: blur()`), animated aurora orbs, noise texture, soft glows, light + dark themes, fully responsive with a mobile drawer. |
| **Super Coding AI** | Six expert modes with hand-written system prompts: **Super Coder**, **Debugger**, **Architect**, **Code Reviewer**, **Teacher (ગુજરાતી)** and **General**. |
| **Verified AI** | Press **Test connection** in Settings and the app makes a real 1-token request straight from your browser to the provider over TLS — only then does the **Verified** pill turn green. The result is remembered per key (a fingerprint, never the raw key) and re-checks automatically when you change keys. |
| **Real token-by-token streaming** | SSE streaming for all four protocols, with reasoning/thinking panels for models that expose them, stop generation, regenerate, retry on error. |
| **Markdown + code** | Syntax-highlighted code blocks (highlight.js), copy & download buttons, sanitized with DOMPurify, GitHub-style markdown (tables, lists, task lists). |
| **Chat history** | Local chat list with auto-titles, search, export/import JSON, delete — stored in your browser only. |
| **Bilingual** | Full English and ગુજરાતી interface; one-click language toggle. |
| **Your keys stay yours** | Keys live in `localStorage` and are sent **only** to the provider you chose, straight from your browser. There is no server-side proxy and no key logging. |
| **Works with zero setup** | **Try demo** streams a local sample answer (code block, reasoning, usage) with no API key at all. |

### Screenshots

| Chat (demo stream) | Settings — BYOK | Gujarati UI | Mobile |
|---|---|---|---|
| ![Chat](docs/screenshots/chat-dark.png) | ![Settings](docs/screenshots/settings.png) | ![Gujarati](docs/screenshots/welcome-gujarati.png) | ![Mobile](docs/screenshots/mobile-dark.png) |

Compare the light theme in [`docs/screenshots/welcome-light.png`](docs/screenshots/welcome-light.png).

---

## 🚀 Quick start

```bash
npm install          # install dependencies
npm run build        # bundle client/ → public/
npm start            # http://localhost:3000
```

Or for development with rebuild-on-change + auto-restart:

```bash
npm run dev
```

`PORT` is respected (`PORT=8080 npm start`, `PORT=0` picks a free port). The server binds to `0.0.0.0`.

### Add your API key (BYOK)

1. Open **Settings → Connection** (gear icon or *Connect AI* on the welcome screen).
2. Pick a provider tab — **OpenAI**, **Anthropic**, **Google Gemini** or **OpenAI-compatible**.
3. Paste your key (or set the base URL + model for a custom/local endpoint).
4. Press **Test connection** — you should see a green latency result.
5. **Save** and start chatting. The **Verified** pill in the top bar turns green.

| Provider | Default model | Endpoint | Notes |
|---|---|---|---|
| OpenAI | `gpt-6.2-sol` | `POST /v1/responses` | Bearer key, streaming + reasoning |
| Anthropic | `claude-sonnet-5-5` | `POST /v1/messages` | uses `anthropic-dangerous-direct-browser-access` for direct browser calls |
| Google Gemini | `gemini-4-hydrogen` | `POST /v1beta/models/{model}:streamGenerateContent?alt=sse` | key sent in `x-goog-api-key` header |
| OpenAI-compatible | `qwen3:8b` | `${baseUrl}/chat/completions` | Ollama: `http://localhost:11434/v1` |

Model list and per-1K token cost estimates are shown in the model picker; each answer shows
token usage, estimated cost and latency.

---

## 🧠 Modes (the "super coding" part)

| Mode | What you get |
|---|---|
| ⚡ **Super Coder** | Complete, runnable code with file paths, install commands, edge cases/security notes and a short next-steps list. |
| 🐞 **Debugger** | Root-cause ranking, minimal diff-like fix and a verification checklist. |
| 🏗 **Architect** | Architecture sections with ASCII diagram, data model, API contracts, scaling, failure modes. |
| 🔍 **Code Reviewer** | Findings grouped as Critical / Major / Minor / Nit with concrete fixes and a verdict. |
| 🎓 **Teacher (ગુજરાતી)** | Explains in simple Gujarati with English code/comments and revision questions. |
| ✨ **General** | Everyday questions and writing. |

You can also add your own extra instructions in **Settings → Model → Custom instructions**, pick
temperature and max tokens, and attach text/code files to a message.

---

## 🧪 Tests — three independent suites

| Suite | What it covers | Command |
|---|---|---|
| **Unit** (96 tests) | Provider request builders for all 4 protocols, SSE parsers & cumulative usage merging, chat store, markdown → safe HTML, utils + i18n | `npm run test:unit` |
| **Integration** (13 tests) | Express app via supertest: health, catalog, static assets/SPA fallback, security headers, malformed JSON, connection test against a mock provider, error mapping, no key echo | `npm run test:integration` |
| **End-to-end** (20 tests) | Real Chromium via puppeteer-core: liquid-glass rendering, fonts, demo streaming, history persistence, copy button, settings/BYOK verification, model/mode pickers, Gujarati toggle, theme, search/delete, mobile drawer, mocked SSE streaming for OpenAI / Anthropic / Gemini / custom, retryable error cards | `npm run test:e2e` |

Run everything:

```bash
npm run test:all
```

> The e2e suite auto-skips if no Chromium/Chrome binary is found. Set `CHROMIUM_PATH` to point at
> a browser binary (CI uses the pre-installed Google Chrome). Puppeteer is a dev-only dependency;
> the app itself only needs Express.

Regenerate README screenshots (needs Chromium + `npm run build`):

```bash
npm run screenshots
```

---

## ☁️ Deploy

### GitHub Pages (static, no backend needed)

The whole app runs in the browser, so the `public/` build is a complete static site:

- Workflow [`deploy-pages.yml`](.github/workflows/deploy-pages.yml) builds `public/`, runs all three
  test suites, uploads the Pages artifact and publishes it to `gh-pages`.
- In the repository: **Settings → Pages → Build and deployment → Source: GitHub Actions** (if Pages
  is not already enabled).
- Live at `https://solankiashokbhai924-rgb.github.io/Dev-clients-/`.

### Any Node host (Render, Railway, Fly, a VPS…)

```bash
npm ci && npm run build && npm start   # serves public/ + /api on PORT (default 3000)
```

`/api/health`, `/api/providers` and `/api/test-connection` are available on the Node server, but the
browser talks to AI providers directly, so the static Pages build has full functionality.

---

## 🔒 Privacy & security

- API keys are stored **only** in your browser's `localStorage` (`devclients.settings.v1`).
- Requests go directly from your browser to the provider's official HTTPS endpoint; the app server
  never receives your key.
- No analytics, no accounts, no cookies, no tracking.
- Markdown is sanitized with DOMPurify before rendering.
- Use the **Data** tab to export or wipe all local data.

---

## 🛠 Tech stack

- **Frontend**: vanilla ES modules (`client/`) bundled with esbuild → `public/`, hand-written CSS
  design system (~50 KB) with liquid-glass surfaces, self-hosted Inter + Noto Sans Gujarati fonts.
- **Markdown**: marked + highlight.js + DOMPurify.
- **Backend**: minimal Express server (`index.js`, `src/app.js`, `src/providers.js`) for local
  serving, health/catalog endpoints and the connection-test helper.
- **Tests**: `node --test`, supertest, jsdom, puppeteer-core.

```
client/      UI source (app.js, api.js, streams.js, markdown.js, store.js, modes.js, i18n.js, styles.css, icons.js)
src/         provider catalog + Express app
scripts/     build.mjs, screenshots.mjs
public/      static build output (what gets deployed)
test/        unit/, integration/, e2e/, helpers/
docs/        screenshots used in this README
```

---

## 📜 License

MIT — see [LICENSE](LICENSE).

---

## 🇮🇳 ગુજરાતીમાં

**DevClients AI** એ એક હાઇ-પાવર AI ચેટ વર્કસ્પેસ છે — ChatGPT અને Claude જેવું **liquid glass**
ઇન્ટરફેસ, **Super Coding AI** મોડ્સ અને **Verified AI** કનેક્શન ચેક સાથે.

![Gujarati welcome](docs/screenshots/welcome-gujarati.png)

### મુખ્ય ફીચર્સ

- **ચાર પ્રોવાઇડર, એક જ જગ્યા** — OpenAI, Anthropic (Claude), Google Gemini અને કોઈપણ
  OpenAI-compatible એન્ડપોઇન્ટ (Ollama, LM Studio, vLLM વગેરે).
- **Liquid glass UI** — ફ્રોસ્ટેડ ગ્લાસ પેનલ, એનિમેટેડ ઓરોરા, લાઇટ/ડાર્ક થીમ, મોબાઇલ ડ્રોઅર.
- **Super Coding AI** — છ મોડ્સ: Super Coder, Debugger, Architect, Code Reviewer,
  Teacher (ગુજરાતી) અને General. દરેક મોડમાં અલગ પ્રોફેશનલ સિસ્ટમ પ્રોમ્પ્ટ.
- **Verified AI** — "Test connection" બટન સાચી 1-ટોકન રિક્વેસ્ટ કરીને ખાતરી કરે છે કે તમારી
  કી અને મોડેલ કામ કરે છે; ટોપ બારમાં લીલી **Verified** પિલ દેખાય છે.
- **સાચું સ્ટ્રીમિંગ** — જવાબ ટોકન-બાય-ટોકન આવે છે, વચ્ચે રોકી શકાય, ફરી બનાવી શકાય,
  રીઝનીંગ પેનલ પણ દેખાય છે.
- **કોડ બ્લોક્સ** — સિન્ટેક્સ હાઇલાઇટિંગ, કોપી અને ડાઉનલોડ બટન, સુરક્ષિત માર્કડાઉન.
- **ચેટ હિસ્ટ્રી** — સર્ચ, એક્સપોર્ટ/ઇમ્પોર્ટ, ડિલીટ; બધું તમારા બ્રાઉઝરમાં જ સેવ થાય છે.
- **બે ભાષા** — આખું ઇન્ટરફેસ English અને ગુજરાતીમાં; એક ક્લિકમાં બદલો.
- **તમારી કી તમારી પાસે** — API કી ફક્ત બ્રાઉઝરના `localStorage` માં રહે છે અને સીધી
  પ્રોવાઇડરને જ મોકલાય છે. સર્વર કી જોતું નથી.
- **કી વગર પણ ચાલે** — **Try demo** બટન લોકલ સેમ્પલ જવાબ સ્ટ્રીમ કરે છે.

### શરૂ કેવી રીતે કરવું

```bash
npm install
npm run build
npm start        # http://localhost:3000
```

1. **Settings → Connection** ખોલો (ગિયર આઇકન અથવા *Connect AI*).
2. પ્રોવાઇડર પસંદ કરો — OpenAI / Anthropic / Google Gemini / OpenAI-compatible.
3. તમારી API કી પેસ્ટ કરો (લોકલ મોડેલ માટે base URL અને model નામ આપો).
4. **Test connection** દબાવો — લીલો રિઝલ્ટ આવે એટલે **Save** કરો.
5. Super Coder મોડ પસંદ કરીને તમારો પ્રશ્ન લખો — જવાબ સ્ટ્રીમ થશે.

### ત્રણ રીતે ટેસ્ટ કરેલી એપ

| ટેસ્ટ | શું ચેક થાય છે | કમાન્ડ |
|---|---|---|
| **Unit** (96) | પ્રોવાઇડર રિક્વેસ્ટ, SSE પાર્સર, સ્ટોર, માર્કડાઉન, i18n | `npm run test:unit` |
| **Integration** (13) | Express સર્વર API, સ્ટેટિક ફાઇલો, સિક્યોરિટી હેડર, એરર હેન્ડલિંગ | `npm run test:integration` |
| **E2E** (20) | સાચા Chromium માં આખું UI, ડેમો સ્ટ્રીમિંગ, BYOK, ચારેય પ્રોવાઇડરનું મોક SSE સ્ટ્રીમિંગ | `npm run test:e2e` |

બધું એકસાથે: `npm run test:all`

### GitHub પર ડિપ્લોય

- `main` બ્રાન્ચ પર પુશ કે *Deploy to GitHub Pages* વર્કફ્લો મેન્યુઅલી ચલાવો.
- વર્કફ્લો `public/` બિલ્ડ કરે છે, ત્રણેય ટેસ્ટ ચલાવે છે અને GitHub Pages પર પબ્લિશ કરે છે
  (પહેલી વાર **Settings → Pages → Source: GitHub Actions** સિલેક્ટ કરવું પડે).
- લાઇવ લિંક: https://solankiashokbhai924-rgb.github.io/Dev-clients-/

### ડિસ્ક્લેમર

આ એપ તમારી પોતાની API કી વાપરે છે; વપરાશનો ખર્ચ તમારા પ્રોવાઇડર પ્રમાણે થાય છે. દરેક જવાબ
સાથે અંદાજિત ટોકન અને કિંમત બતાવવામાં આવે છે.

---

MIT © [solankiashokbhai924-rgb](https://github.com/solankiashokbhai924-rgb)
