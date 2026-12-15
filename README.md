# DevClients Agent (early prototype)

A Go-hosted AI assistant and Android wrapper. Chat calls the selected configured provider once; Agent team runs a planner, two independent specialists in parallel, and a final reviewer. The app streams progress between stages, not model tokens. An optional user-supplied arithmetic expression is evaluated by a restricted calculator and its result is included in the prompt. Agents cannot invoke tools autonomously, browse, execute code, access server files, or perform real-world actions. This is not ChatGPT/Arena feature parity.

## Run locally

Requires Go 1.22+. Set a long random access token and a server-side provider API key; never put the provider key in the app or Git. Costs are incurred against your provider account (four calls per Agent team message).

```sh
export OPENAI_API_KEY='your-provider-key' # Configure at least one provider
# export ANTHROPIC_API_KEY='your-provider-key'
# export GEMINI_API_KEY='your-provider-key'
export APP_ACCESS_TOKEN='a-random-secret-of-at-least-32-characters'
export OPENAI_MODEL='gpt-4o-mini' # optional
# export ANTHROPIC_MODEL='claude-sonnet-4-5' # optional
# export GEMINI_MODEL='gemini-2.5-flash' # optional
# Comma-separated trusted web origins, if hosting the UI separately:
export ALLOWED_ORIGINS='https://your-web-app.example'
go test ./...
npm ci && npm test # web tests
go run ./cmd/server
```

Visit http://localhost:3000, open connection settings, leave the server URL blank, and enter the access token. The Android app requires a publicly reachable HTTPS server URL. Capacitor Android's `https://localhost` origin is allowed by default. The access token is held in session storage. Conversations stay in memory by default, with local search and up to 20 separate chats. If explicitly enabled in settings, chats are saved **unencrypted** in local storage on that device. Disabling this setting attempts to remove the saved chats; exported files remain until manually deleted. Prompts, attached text, and agent drafts are sent to the selected provider. Text files up to 10 KB can be inserted into the prompt; review them before sending. The current conversation can be exported as a local text file, which may contain sensitive information. Deleting a conversation removes it from the app and updates opted-in storage; closing the session clears in-memory chats when saving is off. Do not send sensitive information without reviewing provider policies.

## Android

Install Node 22, Java 21 and Android SDK, then `npm ci && npx cap add android && npx cap sync android`, followed by `cd android && ./gradlew assembleDebug`. The Actions workflow builds a **debug-signed APK artifact**, which can be downloaded from the workflow run and installed manually. It is not a production release. The Android project is generated and intentionally not checked in.

A Google Play release requires an Android App Bundle, a stable package ID, a private release signing key, Play Console account, privacy disclosures, a hosted backend and a tested upgrade path. Debug builds cannot be uploaded to Play as production releases. No release signing keys are supplied here.

## Administrator-provisioned accounts (early access)

Instead of the single shared `APP_ACCESS_TOKEN` (local testing only), operators can configure `APP_USERS_JSON` with a separate random bearer token for each user. Store **only SHA-256 digests** in this configuration and deliver each raw token privately to its user. Generate each token with a cryptographically secure generator, for example `openssl rand -hex 32`; never use passwords, guessable phrases or reuse a token. In a trusted shell, calculate its digest with `printf %s "$TOKEN" | sha256sum`. Do not commit tokens or account configuration; inject them using a secret manager.

Example configuration shape (replace the digest with the 64 hex characters from the command, not the raw token):

```json
[{"id":"user1","token_sha256":"REPLACE_WITH_64_HEX_DIGEST","credits_per_hour":40}]
```

Set this JSON as `APP_USERS_JSON`; if set, it takes precedence over `APP_ACCESS_TOKEN`. Credentials are compared as SHA-256 digests. A chat request reserves one credit and an agent request reserves four, before calling providers. Invalid credentials fail closed. Credits are charged even if a provider fails or the user cancels. Per-account quotas and the global limit are **in memory**: they reset on restart and are not shared across replicas. This is an admin-provisioned access mechanism, not user registration, password login, token recovery, a billing system, or a reliable spend cap. Revoke a token by removing its digest and restarting all instances.

## Deployment and security limits

This prototype is **not safe for open public deployment**. There is no self-service identity, distributed/persistent quota enforcement, billing, durable audit trail, automated abuse prevention, or provider budget cap. The fallback `APP_ACCESS_TOKEN` is shared and suitable only for local testing. Before public use, implement proper account lifecycle and revocation, distributed quotas, provider budget limits, monitoring, secure secret management, privacy policy and an external security review. Put the Go server behind HTTPS; never expose an access token over plain HTTP. Restrict CORS origins. Changing the app ID after release can prevent upgrades.

The Go server calls fixed OpenAI, Anthropic and Gemini API URLs only. Provider keys never enter the app. A global in-memory limit (20 chat requests per minute and four concurrent requests) is only a basic safety measure. Provider redirects are disabled. Token-by-token streaming, image/PDF attachments, browsing, autonomous tool-using agents, and Play release automation are not implemented.
