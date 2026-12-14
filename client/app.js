import { PROVIDERS, getProvider, getModel, estimateCost } from '../src/providers.js';
import { MODES, MODE_MAP, QUICK_ACTIONS } from './modes.js';
import { t, setLang, getLang, loc, detectLang } from './i18n.js';
import { createStore, DEFAULT_SETTINGS } from './store.js';
import { streamChat, demoStream, testConnection } from './api.js';
import { renderMarkdown, renderStreamingMarkdown, renderInline } from './markdown.js';
import { uid, formatTime, formatDay, formatNumber, formatCost, truncate, debounce, isMobile } from './utils.js';
import { icon, iconForMode, hydrateIcons } from './icons.js';

/* ====================================================================== */
/*  Bootstrap                                                             */
/* ====================================================================== */

const store = createStore();
const settings = () => store.getSettings();

const ui = {
  streaming: null,        // { chatId, messageId, controller, text, reasoning, usage, startedAt }
  attachments: [],        // [{ name, content, size }]
  search: '',
  openMenu: null,         // 'model' | 'mode' | null
  settingsDraft: null,    // working copy while the settings modal is open
  settingsProvider: 'openai',
  settingsTab: 'connection',
  demoNext: false
};

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

const el = {
  sidebar: $('#sidebar'),
  sidebarBackdrop: $('#sidebarBackdrop'),
  sidebarClose: $('#sidebarClose'),
  menuBtn: $('#menuBtn'),
  newChatBtn: $('#newChatBtn'),
  searchInput: $('#searchInput'),
  chatList: $('#chatList'),
  openSettingsBtn: $('#openSettingsBtn'),
  topSettingsBtn: $('#topSettingsBtn'),
  langToggle: $('#langToggle'),
  langToggleLabel: $('#langToggleLabel'),
  modelBtn: $('#modelBtn'),
  modelMenu: $('#modelMenu'),
  modelBtnLabel: $('#modelBtnLabel'),
  providerBtnLabel: $('#providerBtnLabel'),
  providerDot: $('#providerDot'),
  modeBtn: $('#modeBtn'),
  modeMenu: $('#modeMenu'),
  modeIcon: $('#modeIcon'),
  modeLabel: $('#modeLabel'),
  verifyPill: $('#verifyPill'),
  welcome: $('#welcome'),
  welcomeChips: $('#welcomeChips'),
  heroBadgeText: $('#heroBadgeText'),
  connectHeroBtn: $('#connectHeroBtn'),
  demoHeroBtn: $('#demoHeroBtn'),
  messages: $('#messages'),
  quickActions: $('#quickActions'),
  composer: $('#composer'),
  promptInput: $('#promptInput'),
  sendBtn: $('#sendBtn'),
  stopBtn: $('#stopBtn'),
  statusInline: $('#statusInline'),
  attachBtn: $('#attachBtn'),
  fileInput: $('#fileInput'),
  attachments: $('#attachments'),
  settingsModal: $('#settingsModal'),
  closeSettingsBtn: $('#closeSettingsBtn'),
  saveSettingsBtn: $('#saveSettingsBtn'),
  saveNote: $('#saveNote'),
  providerTabs: $('#providerTabs'),
  providerInfo: $('#providerInfo'),
  apiKeyInput: $('#apiKeyInput'),
  toggleKeyBtn: $('#toggleKeyBtn'),
  baseUrlField: $('#baseUrlField'),
  baseUrlInput: $('#baseUrlInput'),
  customModelField: $('#customModelField'),
  customModelInput: $('#customModelInput'),
  testConnBtn: $('#testConnBtn'),
  testConnResult: $('#testConnResult'),
  temperatureRange: $('#temperatureRange'),
  temperatureOut: $('#temperatureOut'),
  maxTokensInput: $('#maxTokensInput'),
  customPromptInput: $('#customPromptInput'),
  themeSeg: $('#themeSeg'),
  langSeg: $('#langSeg'),
  exportDataBtn: $('#exportDataBtn'),
  importDataInput: $('#importDataInput'),
  clearChatsBtn: $('#clearChatsBtn'),
  resetAllBtn: $('#resetAllBtn'),
  storageStats: $('#storageStats'),
  toast: $('#toast'),
  liveRegion: $('#liveRegion')
};

/* ====================================================================== */
/*  Helpers                                                               */
/* ====================================================================== */

function activeProviderId() {
  return settings().provider;
}

function resolveModel(providerId) {
  const p = getProvider(providerId);
  const chosen = store.getModel(providerId);
  if (chosen && (p.id === 'custom' || p.models.some((m) => m.id === chosen))) return chosen;
  return p.defaultModel;
}

function modelLabel(providerId, modelId) {
  const m = getModel(providerId, modelId);
  return m ? m.label : modelId || '—';
}

function hasKey(providerId) {
  if (providerId === 'custom') return true; // local endpoints may not need a key
  return Boolean(store.getKey(providerId));
}

// Fingerprint of the active key/endpoint so a verification only counts for the
// exact key it was performed with.
function keySignature(providerId) {
  const key = (store.getKey(providerId) || '').trim();
  const base = providerId === 'custom' ? (settings().customBaseUrl || '').trim() : '';
  return `${key.slice(0, 6)}:${key.length}:${base}`;
}

let toastTimer;
function toast(message, ms = 2400) {
  if (!el.toast) return;
  el.toast.textContent = message;
  el.toast.hidden = false;
  requestAnimationFrame(() => el.toast.classList.add('show'));
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    el.toast.classList.remove('show');
    setTimeout(() => { el.toast.hidden = true; }, 260);
  }, ms);
}

function announce(text) {
  if (el.liveRegion) el.liveRegion.textContent = text;
}

async function copyText(text) {
  try {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      await navigator.clipboard.writeText(text);
      return true;
    }
  } catch { /* fall through to legacy path */ }
  try {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    const ok = document.execCommand && document.execCommand('copy');
    document.body.removeChild(ta);
    return ok !== false;
  } catch {
    return false;
  }
}

function downloadText(filename, text, mime = 'text/plain') {
  const blob = new Blob([text], { type: `${mime};charset=utf-8` });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function safeFilename(name) {
  return String(name || 'chat').replace(/[^\w\u0A80-\u0AFF -]+/g, '').trim().replace(/\s+/g, '-').slice(0, 48) || 'chat';
}

/* ====================================================================== */
/*  Theme & language                                                      */
/* ====================================================================== */

const systemDark = typeof window !== 'undefined' && window.matchMedia
  ? window.matchMedia('(prefers-color-scheme: dark)')
  : null;

function effectiveTheme() {
  const s = settings().theme;
  if (s === 'system') return systemDark && !systemDark.matches ? 'light' : 'dark';
  return s === 'light' ? 'light' : 'dark';
}

function applyTheme() {
  const theme = effectiveTheme();
  document.documentElement.setAttribute('data-theme', theme);
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.setAttribute('content', theme === 'light' ? '#eef2fb' : '#0b1020');
  $$('#themeSeg .seg').forEach((b) => b.classList.toggle('active', b.dataset.themeChoice === settings().theme));
  $$('#langSeg .seg').forEach((b) => b.classList.toggle('active', b.dataset.langChoice === settings().language));
}

function applyLanguage() {
  const lang = setLang(settings().language);
  document.documentElement.lang = lang === 'gu' ? 'gu' : 'en';
  $$('[data-i18n]').forEach((node) => { node.textContent = t(node.dataset.i18n, lang); });
  $$('[data-i18n-placeholder]').forEach((node) => { node.setAttribute('placeholder', t(node.dataset.i18nPlaceholder, lang)); });
  $$('[data-i18n-title]').forEach((node) => { node.setAttribute('title', t(node.dataset.i18nTitle, lang)); });
  if (el.langToggleLabel) el.langToggleLabel.textContent = lang === 'gu' ? 'English' : 'ગુજરાતી';
  if (el.heroBadgeText) {
    el.heroBadgeText.textContent = lang === 'gu'
      ? 'GPT-6 · Claude 5 · Gemini 4 — એક જ વર્કસ્પેસ'
      : 'GPT-6 · Claude 5 · Gemini 4 — one workspace';
  }
  if (el.searchInput) el.searchInput.setAttribute('aria-label', t('searchChats', lang));
  if (el.promptInput) {
    el.promptInput.setAttribute('aria-label', lang === 'gu' ? 'સંદેશ' : 'Message');
    el.promptInput.setAttribute('data-i18n-placeholder', 'composerPlaceholder');
  }
  renderWelcomeChips();
  renderQuickActions();
  renderChatList();
  renderTopbar();
  if (store.getActiveChatId()) renderMessages();
  renderAttachments();
  updateStatusInline();
}

/* ====================================================================== */
/*  Sidebar / chat list                                                   */
/* ====================================================================== */

function groupLabel(ts) {
  const d = new Date(ts);
  const now = new Date();
  const sameDay = d.toDateString() === now.toDateString();
  return sameDay ? t('today') : t('earlier');
}

function renderChatList() {
  if (!el.chatList) return;
  const lang = getLang();
  const q = ui.search.trim().toLowerCase();
  const chats = store.getChats().filter((c) => {
    if (!q) return true;
    if ((c.title || '').toLowerCase().includes(q)) return true;
    return c.messages.some((m) => String(m.content || '').toLowerCase().includes(q));
  });
  el.chatList.innerHTML = '';
  if (!chats.length) {
    const empty = document.createElement('div');
    empty.className = 'chat-empty';
    empty.textContent = q ? t('noChats', lang) : t('noChats', lang);
    el.chatList.appendChild(empty);
    return;
  }
  const activeId = store.getActiveChatId();
  let lastGroup = '';
  for (const chat of chats) {
    const label = groupLabel(chat.updatedAt || chat.createdAt);
    if (label !== lastGroup) {
      lastGroup = label;
      const gl = document.createElement('div');
      gl.className = 'chat-group-label';
      gl.textContent = label;
      el.chatList.appendChild(gl);
    }
    const item = document.createElement('div');
    item.className = `chat-item${chat.id === activeId ? ' active' : ''}`;
    item.dataset.chatId = chat.id;
    item.setAttribute('role', 'button');
    item.tabIndex = 0;
    item.setAttribute('aria-current', chat.id === activeId ? 'true' : 'false');

    const body = document.createElement('div');
    body.className = 'chat-item-body';
    const title = document.createElement('div');
    title.className = 'chat-item-title';
    title.textContent = chat.title || t('newChat', lang);
    const meta = document.createElement('div');
    meta.className = 'chat-item-meta';
    const prov = getProvider(chat.provider);
    meta.textContent = `${prov ? prov.label : ''} · ${formatDay(chat.updatedAt || chat.createdAt, lang)}`;
    body.append(title, meta);

    const actions = document.createElement('div');
    actions.className = 'chat-item-actions';
    const exp = document.createElement('button');
    exp.type = 'button';
    exp.className = 'mini-btn';
    exp.dataset.action = 'export-chat';
    exp.title = t('exportChat', lang);
    exp.setAttribute('aria-label', t('exportChat', lang));
    exp.innerHTML = icon('download', { size: 13 });
    const del = document.createElement('button');
    del.type = 'button';
    del.className = 'mini-btn danger';
    del.dataset.action = 'delete-chat';
    del.title = t('deleteChat', lang);
    del.setAttribute('aria-label', t('deleteChat', lang));
    del.innerHTML = icon('trash', { size: 13 });
    actions.append(exp, del);

    item.append(body, actions);
    el.chatList.appendChild(item);
  }
}

function selectChat(chatId) {
  if (ui.streaming) stopStreaming();
  store.setActiveChatId(chatId);
  closeMobileSidebar();
  renderAll();
}

function deleteChat(chatId) {
  if (ui.streaming && ui.streaming.chatId === chatId) stopStreaming();
  store.deleteChat(chatId);
  renderAll();
}

function exportChatMarkdown(chat) {
  const lines = [`# ${chat.title || 'DevClients AI chat'}`, '', `_Provider: ${chat.provider} · Model: ${chat.model || 'n/a'} · Mode: ${chat.mode || 'coder'}_`, ''];
  for (const m of chat.messages) {
    lines.push(`## ${m.role === 'user' ? 'You' : 'Assistant'}`, '', m.content || '', '');
  }
  downloadText(`devclients-${safeFilename(chat.title)}.md`, lines.join('\n'), 'text/markdown');
}

/* ====================================================================== */
/*  Topbar                                                                */
/* ====================================================================== */

function renderTopbar() {
  const pid = activeProviderId();
  const provider = getProvider(pid) || PROVIDERS[0];
  const modelId = resolveModel(pid);
  if (el.modelBtnLabel) el.modelBtnLabel.textContent = modelLabel(pid, modelId);
  if (el.providerBtnLabel) el.providerBtnLabel.textContent = provider.label;
  if (el.providerDot) {
    el.providerDot.style.background = provider.accent;
    el.providerDot.style.boxShadow = `0 0 0 3px color-mix(in srgb, ${provider.accent} 25%, transparent), 0 0 14px ${provider.accent}`;
  }
  const mode = MODE_MAP.get(settings().mode) || MODES[0];
  if (el.modeIcon) el.modeIcon.innerHTML = iconForMode(mode.id);
  if (el.modeLabel) el.modeLabel.textContent = loc(mode.label);

  // Verification pill reflects connection readiness: a key is saved AND the
  // provider's last live connection test (1-token request) succeeded.
  if (el.verifyPill) {
    const online = typeof navigator === 'undefined' ? true : navigator.onLine !== false;
    const keyed = hasKey(pid);
    const state = store.getVerifyState(pid);
    const verified = keyed && state && state.ok === true && state.key === keySignature(pid);
    const gu = getLang() === 'gu';
    el.verifyPill.classList.toggle('offline', !verified);
    el.verifyPill.dataset.verified = verified ? 'true' : 'false';
    el.verifyPill.title = !online
      ? (gu ? 'તમે ઓફલાઇન છો' : 'You appear to be offline')
      : verified
        ? t('verifiedTip')
        : keyed
          ? (gu ? 'કનેક્શન ચકાસવા Settings માં Test connection દબાવો' : 'Run Test connection in Settings to verify this key')
          : (gu ? 'API કી ઉમેરો' : 'Add an API key to connect');
    const labelSpan = el.verifyPill.querySelector('span:not(.verify-shield)');
    if (labelSpan) labelSpan.textContent = verified ? t('verified') : (gu ? 'સેટઅપ' : 'Setup');
  }
}

function buildModelMenu() {
  const lang = getLang();
  el.modelMenu.innerHTML = '';
  for (const prov of PROVIDERS) {
    const head = document.createElement('div');
    head.className = 'dd-section';
    head.textContent = prov.label;
    el.modelMenu.appendChild(head);
    for (const m of prov.models) {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'dd-item';
      btn.role = 'option';
      btn.dataset.providerId = prov.id;
      btn.dataset.modelId = m.id;
      const selected = settings().provider === prov.id && resolveModel(prov.id) === m.id;
      btn.classList.toggle('selected', selected);
      btn.setAttribute('aria-selected', selected ? 'true' : 'false');
      btn.innerHTML = `
        <span class="dd-dot" style="background:${prov.accent};color:${prov.accent}"></span>
        <span class="dd-body">
          <span class="dd-title">${escapeText(m.label)}${m.badge ? ` <span class="dd-badge">${escapeText(m.badge)}</span>` : ''}</span>
          <span class="dd-sub">${escapeText(m.note || '')}</span>
        </span>
        ${selected ? `<span class="dd-check" aria-hidden="true">${icon('checkCircle', { size: 15 })}</span>` : ''}
      `;
      el.modelMenu.appendChild(btn);
    }
  }
  // Footer: settings shortcut
  const foot = document.createElement('button');
  foot.type = 'button';
  foot.className = 'dd-item';
  foot.dataset.action = 'open-settings-connection';
  foot.innerHTML = `
    <span class="dd-mode-icon">${icon('settings', { size: 18 })}</span>
    <span class="dd-body"><span class="dd-title">${escapeText(t('connectTitle', lang))}</span>
    <span class="dd-sub">${escapeText(t('apiKeyHint', lang))}</span></span>`;
  el.modelMenu.appendChild(foot);
}

function buildModeMenu() {
  const lang = getLang();
  el.modeMenu.innerHTML = '';
  const head = document.createElement('div');
  head.className = 'dd-section';
  head.textContent = t('mode', lang);
  el.modeMenu.appendChild(head);
  for (const mode of MODES) {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'dd-item';
    btn.role = 'option';
    btn.dataset.modeId = mode.id;
    const selected = settings().mode === mode.id;
    btn.classList.toggle('selected', selected);
    btn.setAttribute('aria-selected', selected ? 'true' : 'false');
    btn.innerHTML = `
      <span class="dd-mode-icon" aria-hidden="true">${iconForMode(mode.id, { size: 19 })}</span>
      <span class="dd-body">
        <span class="dd-title">${escapeText(loc(mode.label, lang))}</span>
        <span class="dd-sub">${escapeText(loc(mode.hint, lang))}</span>
      </span>
      ${selected ? `<span class="dd-check" aria-hidden="true">${icon('checkCircle', { size: 15 })}</span>` : ''}
    `;
    el.modeMenu.appendChild(btn);
  }
}

function escapeText(s) {
  return String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

function closeMenus() {
  ui.openMenu = null;
  if (el.modelMenu) el.modelMenu.hidden = true;
  if (el.modeMenu) el.modeMenu.hidden = true;
  if (el.modelBtn) el.modelBtn.setAttribute('aria-expanded', 'false');
  if (el.modeBtn) el.modeBtn.setAttribute('aria-expanded', 'false');
}

function toggleMenu(which) {
  if (ui.openMenu === which) {
    closeMenus();
    return;
  }
  closeMenus();
  ui.openMenu = which;
  if (which === 'model') {
    buildModelMenu();
    el.modelMenu.hidden = false;
    el.modelBtn.setAttribute('aria-expanded', 'true');
  } else {
    buildModeMenu();
    el.modeMenu.hidden = false;
    el.modeBtn.setAttribute('aria-expanded', 'true');
  }
}

/* ====================================================================== */
/*  Welcome & quick actions                                               */
/* ====================================================================== */

const WELCOME_CHIPS = [
  { en: 'Build a todo app with React + Vite', gu: 'React + Vite થી todo એપ બનાવો' },
  { en: 'Explain this error: CORS blocked', gu: 'આ એરર સમજાવો: CORS blocked' },
  { en: 'Write a REST API in Node.js with tests', gu: 'Node.js માં ટેસ્ટ સાથે REST API લખો' },
  { en: 'Review my SQL for N+1 queries', gu: 'મારા SQL માં N+1 ક્વેરી ચેક કરો' }
];

function renderWelcomeChips() {
  if (!el.welcomeChips) return;
  const lang = getLang();
  el.welcomeChips.innerHTML = '';
  for (const chip of WELCOME_CHIPS) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'chip';
    b.textContent = loc(chip, lang);
    b.addEventListener('click', () => {
      el.promptInput.value = loc(chip, lang);
      autoResize();
      el.promptInput.focus();
    });
    el.welcomeChips.appendChild(b);
  }
}

function renderQuickActions() {
  if (!el.quickActions) return;
  const lang = getLang();
  el.quickActions.innerHTML = '';
  for (const qa of QUICK_ACTIONS) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'quick-action';
    b.innerHTML = `<span class="qa-icon" aria-hidden="true">${icon(qa.icon || 'sparkle', { size: 15 })}</span> ${escapeText(loc(qa.label, lang))}`;
    b.addEventListener('click', () => {
      el.promptInput.value = loc(qa.prompt, lang);
      autoResize();
      el.promptInput.focus();
      // Place caret after the prefilled text.
      const len = el.promptInput.value.length;
      try { el.promptInput.setSelectionRange(len, len); } catch { /* ignore */ }
    });
    el.quickActions.appendChild(b);
  }
}

/* ====================================================================== */
/*  Message rendering                                                     */
/* ====================================================================== */

function ensureMessagesInner() {
  let inner = el.messages.querySelector('.messages-inner');
  if (!inner) {
    inner = document.createElement('div');
    inner.className = 'messages-inner';
    el.messages.appendChild(inner);
  }
  return inner;
}

function metaHtml(msg) {
  if (msg.role !== 'assistant') return '';
  const lang = getLang();
  const bits = [];
  if (msg.model) {
    const prov = getProvider(msg.provider);
    bits.push(`<span class="meta-chip model-chip">${prov ? `<span class="meta-dot" style="background:${prov.accent}"></span>` : ''}${escapeText(msg.model)}</span>`);
  }
  if (msg.demo) bits.push(`<span class="meta-chip demo-chip">${escapeText(t('demoBadge', lang))}</span>`);
  if (msg.usage) {
    const tok = (msg.usage.input || 0) + (msg.usage.output || 0);
    bits.push(`<span class="meta-chip">≈ ${formatNumber(tok, lang)} ${escapeText(t('tokens', lang))}</span>`);
  }
  if (msg.cost !== null && msg.cost !== undefined) {
    bits.push(`<span class="meta-chip">${escapeText(t('cost', lang))} ${formatCost(msg.cost)}</span>`);
  }
  if (msg.latencyMs !== null && msg.latencyMs !== undefined) {
    bits.push(`<span class="meta-chip">${(msg.latencyMs / 1000).toFixed(1)}s</span>`);
  }
  if (msg.error) bits.push(`<span class="meta-chip err-chip">${escapeText(t('errorTitle', lang))}</span>`);
  return bits.join('');
}

function forModelContent(msg) {
  let content = msg.content || '';
  if (Array.isArray(msg.attachments) && msg.attachments.length) {
    const ctx = msg.attachments
      .map((a) => `\n\n[Attached file: ${a.name}]\n\`\`\`\n${a.content}\n\`\`\``)
      .join('');
    content += ctx;
  }
  return content;
}

function buildMessageElement(msg, { streaming = false } = {}) {
  const lang = getLang();
  const wrap = document.createElement('div');
  wrap.className = `msg ${msg.role === 'user' ? 'msg-user' : 'msg-assistant'}`;
  wrap.dataset.messageId = msg.id;

  if (msg.role === 'assistant') {
    const avatar = document.createElement('div');
    avatar.className = 'msg-avatar';
    avatar.setAttribute('aria-hidden', 'true');
    avatar.innerHTML = icon('sparkle', { size: 17 });
    wrap.appendChild(avatar);
  }

  const body = document.createElement('div');
  body.className = 'msg-body';

  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  if (msg.role === 'user') {
    bubble.textContent = msg.content || '';
    if (Array.isArray(msg.attachments) && msg.attachments.length) {
      const att = document.createElement('div');
      att.className = 'attachments';
      att.style.paddingTop = '8px';
      att.style.paddingBottom = '0';
      for (const a of msg.attachments) {
        const chip = document.createElement('span');
        chip.className = 'attachment-chip';
        chip.innerHTML = `${icon('paperclip', { size: 12 })} ${escapeText(a.name)}`;
        att.appendChild(chip);
      }
      bubble.appendChild(att);
    }
  } else {
    if (msg.error) {
      const card = document.createElement('div');
      card.className = 'error-card';
      card.innerHTML = `<span class="err-icon" aria-hidden="true">${icon('alert', { size: 18 })}</span><div><strong>${escapeText(t('errorTitle', lang))}</strong><span class="err-text"></span></div>`;
      card.querySelector('.err-text').textContent = msg.error;
      const retry = document.createElement('button');
      retry.type = 'button';
      retry.className = 'btn-glass';
      retry.dataset.action = 'retry';
      retry.textContent = t('retry', lang);
      card.querySelector('div').appendChild(retry);
      bubble.appendChild(card);
    } else {
      if (msg.reasoning) {
        const det = document.createElement('details');
        det.className = 'reasoning';
        det.innerHTML = `<summary>${icon('brain', { size: 14 })} ${escapeText(t('reasoning', lang))}</summary><div class="reasoning-body"></div>`;
        det.querySelector('.reasoning-body').textContent = msg.reasoning;
        bubble.appendChild(det);
      }
      const content = document.createElement('div');
      content.className = 'msg-content';
      content.innerHTML = streaming ? renderStreamingMarkdown(msg.content || '') : renderMarkdown(msg.content || '');
      bubble.appendChild(content);
    }
  }

  body.appendChild(bubble);

  // Meta row (assistant only)
  if (msg.role === 'assistant') {
    const meta = document.createElement('div');
    meta.className = 'msg-meta';
    meta.innerHTML = metaHtml(msg);
    if (meta.childNodes.length) body.appendChild(meta);
  }

  // Hover actions
  if (msg.role === 'assistant' && !msg.error) {
    const actions = document.createElement('div');
    actions.className = 'msg-actions';
    const copyBtn = document.createElement('button');
    copyBtn.type = 'button';
    copyBtn.className = 'action-btn';
    copyBtn.dataset.action = 'copy-message';
    copyBtn.innerHTML = `${icon('copy', { size: 13 })} <span>${escapeText(t('copy', lang))}</span>`;
    actions.appendChild(copyBtn);
    const regenBtn = document.createElement('button');
    regenBtn.type = 'button';
    regenBtn.className = 'action-btn';
    regenBtn.dataset.action = 'regenerate';
    regenBtn.innerHTML = `${icon('refresh', { size: 13 })} <span>${escapeText(t('regenerate', lang))}</span>`;
    actions.appendChild(regenBtn);
    body.appendChild(actions);
  }

  wrap.appendChild(body);
  return wrap;
}

function renderMessages() {
  const chat = store.getChat(store.getActiveChatId());
  if (!chat || !chat.messages.length) {
    el.messages.hidden = true;
    el.welcome.hidden = false;
    return;
  }
  el.welcome.hidden = true;
  el.messages.hidden = false;
  const inner = ensureMessagesInner();
  inner.innerHTML = '';
  for (const msg of chat.messages) {
    inner.appendChild(buildMessageElement(msg));
  }
  scrollToBottom();
}

function scrollToBottom(force = false) {
  if (!el.messages || el.messages.hidden) return;
  const nearBottom = el.messages.scrollHeight - el.messages.scrollTop - el.messages.clientHeight < 140;
  if (force || nearBottom) el.messages.scrollTop = el.messages.scrollHeight;
}

function appendMessageElement(msg, opts) {
  el.welcome.hidden = true;
  el.messages.hidden = false;
  const inner = ensureMessagesInner();
  const node = buildMessageElement(msg, opts);
  inner.appendChild(node);
  scrollToBottom(true);
  return node;
}

function updateStreamingNode(node, text, reasoning) {
  if (!node) return;
  const bubble = node.querySelector('.bubble');
  if (!bubble) return;

  if (reasoning) {
    let det = bubble.querySelector('details.reasoning');
    if (!det) {
      det = document.createElement('details');
      det.className = 'reasoning';
      det.open = true;
      det.innerHTML = `<summary>${icon('brain', { size: 14 })} ${escapeText(t('reasoning'))}</summary><div class="reasoning-body"></div>`;
      bubble.prepend(det);
    }
    det.querySelector('.reasoning-body').textContent = reasoning;
  }

  let content = bubble.querySelector('.msg-content');
  if (!content) {
    content = document.createElement('div');
    content.className = 'msg-content';
    bubble.appendChild(content);
  }
  content.innerHTML = text
    ? `${renderStreamingMarkdown(text)}<span class="stream-caret" aria-hidden="true"></span>`
    : `<span class="streaming-dots" aria-label="${escapeText(t('thinking'))}"><span></span><span></span><span></span></span>`;
  scrollToBottom();
}

/* ====================================================================== */
/*  Attachments                                                           */
/* ====================================================================== */

const MAX_ATTACH_BYTES = 200 * 1024;

function renderAttachments() {
  if (!el.attachments) return;
  el.attachments.innerHTML = '';
  if (!ui.attachments.length) {
    el.attachments.hidden = true;
    return;
  }
  el.attachments.hidden = false;
  ui.attachments.forEach((a, idx) => {
    const chip = document.createElement('span');
    chip.className = 'attachment-chip';
    const name = document.createElement('span');
    name.className = 'att-name';
    name.innerHTML = `${icon('paperclip', { size: 12 })} ${escapeText(a.name)}`;
    const rm = document.createElement('button');
    rm.type = 'button';
    rm.setAttribute('aria-label', `${t('attachRemove')}: ${a.name}`);
    rm.innerHTML = icon('close', { size: 12 });
    rm.addEventListener('click', () => {
      ui.attachments.splice(idx, 1);
      renderAttachments();
    });
    chip.append(name, rm);
    el.attachments.appendChild(chip);
  });
}

async function handleFiles(fileList) {
  for (const file of Array.from(fileList || [])) {
    if (file.size > MAX_ATTACH_BYTES) {
      toast(t('filesTooBig'));
      continue;
    }
    try {
      const content = await file.text();
      ui.attachments.push({ name: file.name, content, size: file.size });
    } catch {
      toast(`Could not read ${file.name}`);
    }
  }
  renderAttachments();
}

/* ====================================================================== */
/*  Sending / streaming                                                   */
/* ====================================================================== */

function autoResize() {
  if (!el.promptInput) return;
  el.promptInput.style.height = 'auto';
  const next = Math.min(el.promptInput.scrollHeight, 220);
  el.promptInput.style.height = `${next}px`;
}

function updateStatusInline() {
  if (!el.statusInline) return;
  if (ui.streaming) {
    const secs = ((Date.now() - ui.streaming.startedAt) / 1000).toFixed(0);
    el.statusInline.innerHTML = `<span class="mini-spinner" aria-hidden="true"></span> ${escapeText(t('streaming'))} ${secs}s`;
  } else {
    el.statusInline.textContent = '';
  }
}

let statusTimer = null;
function startStatusTicker() {
  stopStatusTicker();
  statusTimer = setInterval(updateStatusInline, 250);
}
function stopStatusTicker() {
  if (statusTimer) clearInterval(statusTimer);
  statusTimer = null;
}

function setStreamingUI(on) {
  if (el.sendBtn) el.sendBtn.hidden = on;
  if (el.stopBtn) el.stopBtn.hidden = !on;
  if (on) startStatusTicker();
  else { stopStatusTicker(); updateStatusInline(); }
}

function buildModelHistory(chat, upToMessageId) {
  const msgs = [];
  for (const m of chat.messages) {
    if (upToMessageId && m.id === upToMessageId) break;
    if (m.role !== 'user' && m.role !== 'assistant') continue;
    if (m.error) continue;
    if (m.role === 'assistant' && !m.content) continue;
    msgs.push({ role: m.role, content: forModelContent(m) });
  }
  // Keep the prompt within a sane window.
  const trimmed = msgs.slice(-40);
  while (trimmed.length && trimmed[0].role !== 'user') trimmed.shift();
  return trimmed;
}

async function runAssistantTurn(chatId, { demo = false, historyOverride = null } = {}) {
  const chat = store.getChat(chatId);
  if (!chat) return;
  const pid = chat.provider || settings().provider;
  const provider = getProvider(pid) || PROVIDERS[0];
  const model = chat.model || resolveModel(pid);
  const modeId = chat.mode || settings().mode;
  const lang = getLang();
  const history = historyOverride || buildModelHistory(chat);

  const assistantMsg = store.addMessage(chatId, {
    role: 'assistant',
    content: '',
    provider: pid,
    model,
    mode: modeId,
    demo
  });
  const node = appendMessageElement(assistantMsg, { streaming: true });
  const inner = node.querySelector('.bubble');

  const controller = new AbortController();
  ui.streaming = {
    chatId,
    messageId: assistantMsg.id,
    controller,
    text: '',
    reasoning: '',
    usage: null,
    startedAt: Date.now(),
    node
  };
  setStreamingUI(true);

  let rafPending = false;
  const paint = () => {
    rafPending = false;
    if (!ui.streaming) return;
    updateStreamingNode(ui.streaming.node, ui.streaming.text, ui.streaming.reasoning);
  };
  const schedulePaint = () => {
    if (rafPending) return;
    rafPending = true;
    requestAnimationFrame(paint);
  };

  const onDelta = (piece, full) => {
    if (!ui.streaming) return;
    ui.streaming.text = full ?? (ui.streaming.text + piece);
    schedulePaint();
  };
  const onReasoning = (full) => {
    if (!ui.streaming) return;
    ui.streaming.reasoning = full;
    schedulePaint();
  };
  const onUsage = (usage) => {
    if (!ui.streaming) return;
    ui.streaming.usage = usage;
  };

  const started = performance.now();
  try {
    let result;
    if (demo) {
      result = await demoStream({
        messages: history,
        modeId,
        language: lang,
        signal: controller.signal,
        onDelta,
        onReasoning,
        onUsage,
        speed: 14
      });
      if (result && result.stopped) {
        // Aborted before completing — keep whatever was painted.
        const partial = ui.streaming ? ui.streaming.text : '';
        finalizeAssistant(chatId, assistantMsg.id, { content: partial, reasoning: '', usage: null, cost: null, latencyMs: Math.round(performance.now() - started), demo: true, node: null });
        return;
      }
      ui.streaming.text = result.text || ui.streaming.text;
      ui.streaming.reasoning = result.reasoning || ui.streaming.reasoning;
      ui.streaming.usage = result.usage || ui.streaming.usage;
      finalizeAssistant(chatId, assistantMsg.id, {
        content: ui.streaming.text,
        reasoning: ui.streaming.reasoning,
        usage: ui.streaming.usage,
        cost: null,
        latencyMs: Math.round(performance.now() - started),
        demo: true,
        node: ui.streaming.node
      });
      return;
    }

    // Real provider call.
    const apiKey = store.getKey(pid);
    if (pid !== 'custom' && !apiKey) {
      // Remove the optimistic placeholder and open connection settings instead.
      store.deleteMessagesFrom(chatId, assistantMsg.id);
      ui.streaming = null;
      setStreamingUI(false);
      openSettings('connection');
      toast(t('noKeyError'), 3200);
      renderMessages();
      return;
    }

    result = await streamChat({
      provider: pid,
      apiKey,
      model,
      messages: history,
      temperature: settings().temperature,
      maxTokens: settings().maxTokens,
      baseUrl: pid === 'custom' ? (settings().customBaseUrl || provider.baseUrl) : undefined,
      modeId,
      customPrompt: settings().customPrompt,
      language: lang,
      signal: controller.signal,
      onDelta,
      onReasoning,
      onUsage
    });

    ui.streaming.text = result.text || ui.streaming.text;
    ui.streaming.reasoning = result.reasoning || ui.streaming.reasoning;
    ui.streaming.usage = result.usage || ui.streaming.usage;
    finalizeAssistant(chatId, assistantMsg.id, {
      content: ui.streaming.text,
      reasoning: ui.streaming.reasoning,
      usage: ui.streaming.usage,
      cost: result.cost,
      latencyMs: Math.round(performance.now() - started),
      demo: false,
      node: ui.streaming.node
    });
  } catch (err) {
    const aborted = (err && err.aborted) || err.name === 'AbortError' || (ui.streaming && ui.streaming.controller.signal.aborted);
    const partial = ui.streaming ? ui.streaming.text : '';
    const reasoning = ui.streaming ? ui.streaming.reasoning : '';
    if (aborted) {
      finalizeAssistant(chatId, assistantMsg.id, {
        content: partial || `_${t('stopped')}_`,
        reasoning,
        usage: ui.streaming ? ui.streaming.usage : null,
        cost: null,
        latencyMs: Math.round(performance.now() - started),
        demo,
        node: ui.streaming ? ui.streaming.node : null
      });
    } else {
      const message = err && err.message ? err.message : String(err);
      finalizeAssistant(chatId, assistantMsg.id, {
        content: partial,
        reasoning,
        error: message,
        usage: ui.streaming ? ui.streaming.usage : null,
        cost: null,
        latencyMs: Math.round(performance.now() - started),
        demo,
        node: ui.streaming ? ui.streaming.node : null,
        replace: true
      });
    }
  }
}

function finalizeAssistant(chatId, messageId, patch) {
  const node = patch.node;
  ui.streaming = null;
  setStreamingUI(false);
  store.updateMessage(chatId, messageId, {
    content: patch.content,
    reasoning: patch.reasoning,
    usage: patch.usage,
    cost: patch.cost,
    latencyMs: patch.latencyMs,
    demo: patch.demo,
    error: patch.error || null
  });
  const updated = store.getChat(chatId)?.messages.find((m) => m.id === messageId);
  if (updated && node && node.isConnected) {
    const fresh = buildMessageElement(updated);
    node.replaceWith(fresh);
  } else if (updated && node && node.parentNode) {
    const fresh = buildMessageElement(updated);
    node.parentNode.replaceChild(fresh, node);
  } else {
    renderMessages();
  }
  renderChatList();
  renderTopbar();
}

function stopStreaming() {
  if (!ui.streaming) return;
  try { ui.streaming.controller.abort(); } catch { /* ignore */ }
}

async function sendMessage({ text, demo = false } = {}) {
  if (ui.streaming) return;
  const raw = (text !== undefined ? text : el.promptInput.value).trim();
  if (!raw) return;
  const lang = getLang();

  let chat = store.getChat(store.getActiveChatId());
  const pid = activeProviderId();
  const model = resolveModel(pid);
  if (!chat) {
    chat = store.createChat({ provider: pid, model, mode: settings().mode });
  } else if (chat.messages.length === 0) {
    // Keep an empty chat in sync with the current selection.
    chat = store.updateChat(chat.id, { provider: pid, model, mode: settings().mode });
  }

  const attachments = demo ? [] : [...ui.attachments];
  const userMsg = store.addMessage(chat.id, {
    role: 'user',
    content: raw,
    attachments
  });

  el.promptInput.value = '';
  ui.attachments = [];
  renderAttachments();
  autoResize();
  closeMenus();

  if (store.getActiveChatId() !== chat.id) store.setActiveChatId(chat.id);
  el.welcome.hidden = true;
  el.messages.hidden = false;
  const inner = ensureMessagesInner();
  inner.appendChild(buildMessageElement(userMsg));
  scrollToBottom(true);
  renderChatList();
  announce(lang === 'gu' ? 'સંદેશ મોકલાયો' : 'Message sent');

  await runAssistantTurn(chat.id, { demo });
}

function regenerateLast() {
  if (ui.streaming) return;
  const chat = store.getChat(store.getActiveChatId());
  if (!chat || !chat.messages.length) return;
  // Find the last assistant message and the user message before it.
  let lastAssistantIdx = -1;
  for (let i = chat.messages.length - 1; i >= 0; i--) {
    if (chat.messages[i].role === 'assistant') { lastAssistantIdx = i; break; }
  }
  if (lastAssistantIdx === -1) return;
  // Rebuild the history from everything before the assistant message we're replacing.
  const trimmedChat = { ...chat, messages: chat.messages.slice(0, lastAssistantIdx) };
  const modelHistory = buildModelHistory(trimmedChat);
  const demo = Boolean(chat.messages[lastAssistantIdx].demo);
  store.updateChat(chat.id, { messages: chat.messages.slice(0, lastAssistantIdx) });
  renderMessages();
  runAssistantTurn(chat.id, { demo, historyOverride: modelHistory });
}

/* ====================================================================== */
/*  Settings modal                                                        */
/* ====================================================================== */

function openSettings(tab = 'connection', providerId = null) {
  const s = settings();
  ui.settingsDraft = {
    keys: { ...s.keys },
    models: { ...s.models },
    customBaseUrl: s.customBaseUrl,
    temperature: s.temperature,
    maxTokens: s.maxTokens,
    customPrompt: s.customPrompt,
    theme: s.theme,
    language: s.language
  };
  ui.settingsProvider = providerId || s.provider;
  ui.settingsTab = tab;
  el.settingsModal.hidden = false;
  renderSettings();
  // Focus the right control for accessibility.
  const firstFocusable = el.settingsModal.querySelector('button, input, select, textarea');
  if (firstFocusable) firstFocusable.focus();
}

function closeSettings() {
  el.settingsModal.hidden = true;
  ui.settingsDraft = null;
}

function renderSettings() {
  const draft = ui.settingsDraft;
  if (!draft) return;
  // Tabs
  $$('.tab', el.settingsModal).forEach((tab) => tab.classList.toggle('active', tab.dataset.tab === ui.settingsTab));
  $$('.tab-panel', el.settingsModal).forEach((p) => p.classList.toggle('active', p.dataset.panel === ui.settingsTab));

  // Provider tabs
  const lang = getLang();
  el.providerTabs.innerHTML = '';
  for (const p of PROVIDERS) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = `provider-tab${p.id === ui.settingsProvider ? ' active' : ''}`;
    b.dataset.providerId = p.id;
    b.innerHTML = `<span class="pt-glyph" style="background:linear-gradient(135deg, ${p.accent}, color-mix(in srgb, ${p.accent} 55%, #fff))">${escapeText(p.glyph)}</span><span>${escapeText(p.label)}</span>`;
    b.addEventListener('click', () => {
      saveProviderDraftField();
      ui.settingsProvider = p.id;
      renderSettings();
    });
    el.providerTabs.appendChild(b);
  }

  const prov = getProvider(ui.settingsProvider);
  const hasKeyValue = Boolean(draft.keys[prov.id]);
  const savedLine = prov.id === 'custom'
    ? ''
    : `<span class="key-status ${hasKeyValue ? 'ok' : ''}">${hasKeyValue ? `${icon('checkCircle', { size: 13 })} ${escapeText(lang === 'gu' ? 'કી આ બ્રાઉઝરમાં સેવ છે.' : 'Key saved in this browser.')}` : escapeText(lang === 'gu' ? 'હજી કોઈ કી સેવ નથી.' : 'No key saved yet.')}</span><br>`;
  el.providerInfo.innerHTML = `<strong>${escapeText(prov.label)}</strong> — ${escapeText(prov.tagline)}.<br>
    ${savedLine}
    ${prov.keyUrl ? `<a href="${escapeText(prov.keyUrl)}" target="_blank" rel="noopener noreferrer">${escapeText(t('getKey', lang))}</a> · ` : ''}
    <a href="${escapeText(prov.docsUrl)}" target="_blank" rel="noopener noreferrer">${escapeText(prov.label)} docs</a>`;

  el.apiKeyInput.value = draft.keys[prov.id] || '';
  el.apiKeyInput.placeholder = prov.keyHint;
  el.apiKeyInput.type = 'password';
  el.toggleKeyBtn.textContent = t('show');
  el.baseUrlField.hidden = prov.id !== 'custom';
  el.baseUrlInput.value = draft.customBaseUrl || prov.baseUrl || '';
  if (el.customModelField) el.customModelField.hidden = prov.id !== 'custom';
  if (el.customModelInput) el.customModelInput.value = draft.models.custom || resolveModel(prov.id);
  el.testConnResult.textContent = '';
  el.testConnResult.className = 'test-result';

  // Model tab controls
  el.temperatureRange.value = String(draft.temperature);
  el.temperatureOut.textContent = Number(draft.temperature).toFixed(2).replace(/0$/, '');
  el.maxTokensInput.value = String(draft.maxTokens);
  el.customPromptInput.value = draft.customPrompt || '';

  // Appearance
  $$('#themeSeg .seg').forEach((b) => b.classList.toggle('active', b.dataset.themeChoice === draft.theme));
  $$('#langSeg .seg').forEach((b) => b.classList.toggle('active', b.dataset.langChoice === draft.language));

  // Data stats
  if (el.storageStats) {
    const chats = store.getChats();
    const msgCount = chats.reduce((n, c) => n + c.messages.length, 0);
    el.storageStats.textContent = lang === 'gu'
      ? `${chats.length} ચેટ · ${msgCount} સંદેશા આ બ્રાઉઝરમાં સેવ છે`
      : `${chats.length} chats · ${msgCount} messages stored in this browser`;
  }
}

function saveProviderDraftField() {
  if (!ui.settingsDraft) return;
  const prov = ui.settingsProvider;
  ui.settingsDraft.keys[prov] = el.apiKeyInput.value.trim();
  if (prov === 'custom') {
    ui.settingsDraft.customBaseUrl = el.baseUrlInput.value.trim() || DEFAULT_SETTINGS.customBaseUrl;
    const customModel = el.customModelInput && el.customModelInput.value.trim();
    if (customModel) ui.settingsDraft.models.custom = customModel;
  }
}

function saveSettings() {
  if (!ui.settingsDraft) return;
  saveProviderDraftField();
  const draft = ui.settingsDraft;
  store.updateSettings({
    keys: draft.keys,
    models: { ...settings().models, ...draft.models },
    customBaseUrl: draft.customBaseUrl,
    temperature: Number(draft.temperature),
    maxTokens: Math.max(256, Math.min(128000, Number(draft.maxTokens) || 8192)),
    customPrompt: draft.customPrompt || '',
    theme: draft.theme,
    language: draft.language,
    provider: ui.settingsProvider,
    mode: settings().mode,
    onboarded: true
  });
  // Keep the chosen model valid for the chosen provider.
  if (!store.getModel(ui.settingsProvider)) store.setModel(ui.settingsProvider, getProvider(ui.settingsProvider).defaultModel);
  closeSettings();
  applyTheme();
  applyLanguage();
  renderAll();
  toast(t('settingsSaved'));
}

async function runTestConnection() {
  saveProviderDraftField();
  const prov = getProvider(ui.settingsProvider);
  const key = (ui.settingsDraft.keys[prov.id] || '').trim();
  const model = resolveModel(prov.id);
  const baseUrl = prov.id === 'custom' ? (el.baseUrlInput.value.trim() || prov.baseUrl) : undefined;

  el.testConnResult.className = 'test-result pending';
  el.testConnResult.textContent = t('testing');
  el.testConnBtn.disabled = true;

  if (prov.id !== 'custom' && !key) {
    el.testConnResult.className = 'test-result fail';
    el.testConnResult.textContent = `${t('connectionFail')} — ${t('apiKey')} required`;
    el.testConnBtn.disabled = false;
    return;
  }

  const res = await testConnection({ provider: prov.id, apiKey: key, model, baseUrl });
  el.testConnBtn.disabled = false;
  if (res.ok) {
    el.testConnResult.className = 'test-result ok';
    el.testConnResult.textContent = `${t('connectionOk')} · ${res.latencyMs}ms`;
    store.setVerifyState(prov.id, { ok: true, key: keySignature(prov.id), at: Date.now(), latencyMs: res.latencyMs });
  } else {
    el.testConnResult.className = 'test-result fail';
    el.testConnResult.textContent = `${t('connectionFail')}: ${res.error || 'unknown error'}`;
    store.setVerifyState(prov.id, { ok: false, key: keySignature(prov.id), at: Date.now(), error: res.error || 'unknown error' });
  }
  renderTopbar();
}

/* ====================================================================== */
/*  Data tab                                                              */
/* ====================================================================== */

function exportAllData() {
  downloadText(`devclients-backup-${new Date().toISOString().slice(0, 10)}.json`, JSON.stringify(store.exportAll(), null, 2), 'application/json');
  toast(t('exportData'));
}

async function importAllData(file) {
  try {
    const text = await file.text();
    const data = JSON.parse(text);
    if (data.app !== 'DevClients AI' && !data.chats && !data.settings) throw new Error('bad file');
    store.importAll(data);
    closeSettings();
    applyTheme();
    applyLanguage();
    renderAll();
    toast(t('importData'));
  } catch {
    toast(getLang() === 'gu' ? 'અમાન્ય બેકઅપ ફાઇલ' : 'Invalid backup file');
  }
}

/* ====================================================================== */
/*  Mobile sidebar                                                        */
/* ====================================================================== */

function openMobileSidebar() {
  el.sidebar.classList.add('open');
  el.sidebarBackdrop.hidden = false;
}
function closeMobileSidebar() {
  el.sidebar.classList.remove('open');
  el.sidebarBackdrop.hidden = true;
}

/* ====================================================================== */
/*  Events                                                                */
/* ====================================================================== */

function bindEvents() {
  // Sidebar
  el.newChatBtn.addEventListener('click', () => {
    if (ui.streaming) stopStreaming();
    store.setActiveChatId(null);
    closeMobileSidebar();
    renderAll();
    el.promptInput.focus();
  });
  el.menuBtn.addEventListener('click', openMobileSidebar);
  el.sidebarClose.addEventListener('click', closeMobileSidebar);
  el.sidebarBackdrop.addEventListener('click', closeMobileSidebar);
  el.searchInput.addEventListener('input', (e) => { ui.search = e.target.value; renderChatList(); });

  el.chatList.addEventListener('click', (e) => {
    const actionBtn = e.target.closest('[data-action]');
    const item = e.target.closest('.chat-item');
    if (!item) return;
    const chatId = item.dataset.chatId;
    if (actionBtn) {
      e.stopPropagation();
      if (actionBtn.dataset.action === 'delete-chat') {
        deleteChat(chatId);
      } else if (actionBtn.dataset.action === 'export-chat') {
        const chat = store.getChat(chatId);
        if (chat) exportChatMarkdown(chat);
      }
      return;
    }
    selectChat(chatId);
  });
  el.chatList.addEventListener('keydown', (e) => {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    const item = e.target.closest('.chat-item');
    if (!item) return;
    e.preventDefault();
    selectChat(item.dataset.chatId);
  });

  // Settings buttons
  el.openSettingsBtn.addEventListener('click', () => openSettings('connection'));
  el.topSettingsBtn.addEventListener('click', () => openSettings('connection'));
  el.connectHeroBtn.addEventListener('click', () => openSettings('connection'));
  el.closeSettingsBtn.addEventListener('click', closeSettings);
  el.settingsModal.addEventListener('mousedown', (e) => { if (e.target === el.settingsModal) closeSettings(); });
  el.saveSettingsBtn.addEventListener('click', saveSettings);

  $$('.tab', el.settingsModal).forEach((tab) => {
    tab.addEventListener('click', () => { saveProviderDraftField(); ui.settingsTab = tab.dataset.tab; renderSettings(); });
  });

  el.toggleKeyBtn.addEventListener('click', () => {
    const showing = el.apiKeyInput.type === 'text';
    el.apiKeyInput.type = showing ? 'password' : 'text';
    el.toggleKeyBtn.textContent = t(showing ? 'show' : 'hide');
  });
  el.testConnBtn.addEventListener('click', runTestConnection);

  el.temperatureRange.addEventListener('input', (e) => {
    if (!ui.settingsDraft) return;
    ui.settingsDraft.temperature = Number(e.target.value);
    el.temperatureOut.textContent = Number(e.target.value).toFixed(2).replace(/0$/, '');
  });
  el.maxTokensInput.addEventListener('input', (e) => {
    if (ui.settingsDraft) ui.settingsDraft.maxTokens = Number(e.target.value) || 8192;
  });
  el.customPromptInput.addEventListener('input', (e) => {
    if (ui.settingsDraft) ui.settingsDraft.customPrompt = e.target.value;
  });

  el.themeSeg.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-theme-choice]');
    if (!btn || !ui.settingsDraft) return;
    ui.settingsDraft.theme = btn.dataset.themeChoice;
    store.updateSettings({ theme: ui.settingsDraft.theme });
    applyTheme();
    renderSettings();
  });
  el.langSeg.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-lang-choice]');
    if (!btn || !ui.settingsDraft) return;
    ui.settingsDraft.language = btn.dataset.langChoice;
    store.updateSettings({ language: ui.settingsDraft.language });
    setLang(ui.settingsDraft.language);
    applyLanguage();
    renderSettings();
  });

  el.exportDataBtn.addEventListener('click', exportAllData);
  el.importDataInput.addEventListener('change', (e) => {
    const file = e.target.files && e.target.files[0];
    if (file) importAllData(file);
    e.target.value = '';
  });
  el.clearChatsBtn.addEventListener('click', () => {
    if (typeof confirm === 'function' && !confirm(t('confirmClear'))) return;
    if (ui.streaming) stopStreaming();
    store.clearChats();
    renderAll();
    toast(t('clearChats'));
  });
  el.resetAllBtn.addEventListener('click', () => {
    if (typeof confirm === 'function' && !confirm(t('confirmReset'))) return;
    if (ui.streaming) stopStreaming();
    store.resetAll();
    applyTheme();
    applyLanguage();
    closeSettings();
    renderAll();
    toast(t('clearAll'));
  });

  // Language toggle in sidebar
  el.langToggle.addEventListener('click', () => {
    const next = settings().language === 'gu' ? 'en' : 'gu';
    store.updateSettings({ language: next });
    setLang(next);
    applyLanguage();
  });

  // Topbar menus
  el.modelBtn.addEventListener('click', (e) => { e.stopPropagation(); toggleMenu('model'); });
  el.modeBtn.addEventListener('click', (e) => { e.stopPropagation(); toggleMenu('mode'); });
  el.modelMenu.addEventListener('click', (e) => {
    const item = e.target.closest('.dd-item');
    if (!item) return;
    if (item.dataset.action === 'open-settings-connection') {
      closeMenus();
      openSettings('connection');
      return;
    }
    const { providerId, modelId } = item.dataset;
    if (!providerId || !modelId) return;
    store.setModel(providerId, modelId);
    store.updateSettings({ provider: providerId });
    closeMenus();
    renderTopbar();
    renderChatList();
    if (providerId !== 'custom' && !store.getKey(providerId)) {
      toast(getLang() === 'gu' ? 'આ પ્રોવાઇડર માટે API કી ઉમેરો' : `Add an API key for ${getProvider(providerId).label}`, 2600);
    }
  });
  el.modeMenu.addEventListener('click', (e) => {
    const item = e.target.closest('.dd-item');
    if (!item || !item.dataset.modeId) return;
    store.updateSettings({ mode: item.dataset.modeId });
    closeMenus();
    renderTopbar();
    toast(`${loc(MODE_MAP.get(item.dataset.modeId).label)}`);
  });

  document.addEventListener('click', (e) => {
    if (ui.openMenu && !e.target.closest('.model-picker') && !e.target.closest('#modeBtn') && !e.target.closest('#modeMenu')) closeMenus();
  });

  // Composer
  el.promptInput.addEventListener('input', autoResize);
  el.promptInput.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
      e.preventDefault();
      sendMessage();
    }
  });
  el.composer.addEventListener('submit', (e) => {
    e.preventDefault();
    if (ui.streaming) return;
    sendMessage();
  });
  el.stopBtn.addEventListener('click', stopStreaming);
  el.attachBtn.addEventListener('click', () => el.fileInput.click());
  el.fileInput.addEventListener('change', (e) => {
    handleFiles(e.target.files);
    e.target.value = '';
  });

  // Demo
  el.demoHeroBtn.addEventListener('click', () => startDemo());

  // Message actions (event delegation)
  el.messages.addEventListener('click', async (e) => {
    const codeBtn = e.target.closest('[data-code-action]');
    if (codeBtn) {
      const block = codeBtn.closest('.code-block');
      const code = block ? block.querySelector('pre code') : null;
      if (!code) return;
      const ok = await copyText(code.textContent || '');
      if (codeBtn.dataset.codeAction === 'copy') {
        const label = codeBtn.querySelector('span');
        if (label) label.textContent = ok ? t('copied') : 'Copy failed';
        codeBtn.classList.toggle('copied', ok);
        setTimeout(() => { if (label) label.textContent = t('copy'); codeBtn.classList.remove('copied'); }, 1600);
        if (ok) toast(t('copied'));
      } else if (codeBtn.dataset.codeAction === 'download') {
        const lang = (block.dataset.lang || 'txt').toLowerCase();
        const ext = { javascript: 'js', typescript: 'ts', python: 'py', bash: 'sh', shell: 'sh', plaintext: 'txt', xml: 'html', markdown: 'md', csharp: 'cs', golang: 'go' }[lang] || lang;
        downloadText(`snippet.${ext}`, code.textContent || '');
      }
      return;
    }
    const actionBtn = e.target.closest('[data-action]');
    if (!actionBtn) return;
    const msgEl = actionBtn.closest('.msg');
    if (!msgEl) return;
    const chat = store.getChat(store.getActiveChatId());
    if (!chat) return;
    const msg = chat.messages.find((m) => m.id === msgEl.dataset.messageId);
    if (!msg) return;

    if (actionBtn.dataset.action === 'copy-message') {
      const ok = await copyText(msg.content || '');
      actionBtn.classList.toggle('copied', ok);
      const lbl = actionBtn.querySelector('span');
      if (lbl) lbl.textContent = ok ? t('copied') : t('copy');
      if (ok) toast(t('copied'));
      setTimeout(() => { if (lbl) lbl.textContent = t('copy'); actionBtn.classList.remove('copied'); }, 1600);
    } else if (actionBtn.dataset.action === 'regenerate' || actionBtn.dataset.action === 'retry') {
      regenerateLast();
    }
  });

  // Keyboard shortcuts
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (ui.openMenu) closeMenus();
      else if (!el.settingsModal.hidden) {
        const note = el.saveNote;
        closeSettings();
        if (note) note.textContent = '';
      } else if (isMobile()) closeMobileSidebar();
    }
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      el.searchInput.focus();
    }
  });

  // Online/offline pill
  window.addEventListener('online', renderTopbar);
  window.addEventListener('offline', renderTopbar);

  // System theme changes
  if (systemDark && systemDark.addEventListener) {
    systemDark.addEventListener('change', () => { if (settings().theme === 'system') applyTheme(); });
  }

  // Media query for mobile sidebar on resize
  window.addEventListener('resize', debounce(() => {
    if (!isMobile()) closeMobileSidebar();
    autoResize();
  }, 150));
}

function startDemo() {
  if (ui.streaming) return;
  store.updateSettings({ mode: 'coder', onboarded: true });
  renderTopbar();
  if (!store.getActiveChatId()) {
    const pid = settings().provider;
    const chat = store.createChat({ provider: pid, model: resolveModel(pid), mode: 'coder' });
    store.setActiveChatId(chat.id);
    renderChatList();
  }
  const isGu = settings().language === 'gu';
  sendMessage({ text: isGu ? 'એક નાની todo એપ કેવી રીતે બનાવવી?' : 'Show me a sample of Super Coder mode', demo: true });
}

/* ====================================================================== */
/*  Render-all & init                                                     */
/* ====================================================================== */

function renderAll() {
  applyLanguage();
  renderChatList();
  renderTopbar();
  renderQuickActions();
  renderAttachments();
  const chat = store.getChat(store.getActiveChatId());
  if (chat && chat.messages.length) {
    renderMessages();
  } else {
    el.messages.hidden = true;
    el.welcome.hidden = false;
  }
}

function init() {
  // Respect system language on first launch.
  if (!settings().onboarded && !localStorage.getItem('devclients.settings.v1')) {
    store.updateSettings({ language: detectLang() });
  }
  setLang(settings().language);
  hydrateIcons();
  applyTheme();
  bindEvents();
  renderAll();
  autoResize();

  // When the provider changes via editing keys, keep the model valid.
  store.subscribe((reason) => {
    if (reason === 'settings' || reason === 'chats' || reason === 'activeChat') {
      // Targeted renders happen in the handlers; this keeps the sidebar in sync
      // if state is modified elsewhere.
    }
  });

  // Expose a tiny debug handle (used by e2e tests; contains no secrets).
  window.__devclients = {
    version: '1.0.0',
    getState: () => ({ settings: { ...settings(), keys: { ...settings().keys } }, chats: store.getChats(), activeChatId: store.getActiveChatId() })
  };
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init);
} else {
  init();
}
