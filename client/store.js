/**
 * Local-first state store for DevClients AI.
 * Everything is persisted in localStorage under versioned keys.
 */
import { uid, clone } from './utils.js';

export const STORAGE_KEYS = {
  settings: 'devclients.settings.v1',
  chats: 'devclients.chats.v1',
  activeChat: 'devclients.activeChat.v1'
};

export const DEFAULT_SETTINGS = {
  provider: 'openai',
  keys: {},            // { openai: 'sk-...', anthropic: '...', gemini: '...', custom: '...' }
  models: {},          // { openai: 'gpt-6.2-sol', ... }
  customBaseUrl: 'http://localhost:11434/v1',
  mode: 'coder',
  temperature: 0.4,
  maxTokens: 8192,
  customPrompt: '',
  theme: 'dark',       // 'dark' | 'light' | 'system'
  language: 'en',      // 'en' | 'gu'
  onboarded: false,
  verified: {}         // { providerId: { ok, key, at, latencyMs, error } } — last live Test connection
};

function makeStorage(storage) {
  if (storage) return storage;
  try {
    if (typeof localStorage !== 'undefined') return localStorage;
  } catch { /* privacy mode */ }
  // In-memory fallback so the app still works when storage is blocked.
  const mem = new Map();
  return {
    getItem: (k) => (mem.has(k) ? mem.get(k) : null),
    setItem: (k, v) => mem.set(k, String(v)),
    removeItem: (k) => mem.delete(k)
  };
}

export function createStore(storage) {
  const store = makeStorage(storage);
  const listeners = new Set();

  const readJSON = (key, fallback) => {
    try {
      const raw = store.getItem(key);
      if (!raw) return clone(fallback);
      const parsed = JSON.parse(raw);
      return parsed === null || parsed === undefined ? clone(fallback) : parsed;
    } catch {
      return clone(fallback);
    }
  };
  const writeJSON = (key, value) => {
    try { store.setItem(key, JSON.stringify(value)); } catch { /* quota or blocked */ }
  };

  let settings = { ...clone(DEFAULT_SETTINGS), ...readJSON(STORAGE_KEYS.settings, {}) };
  settings.keys = { ...(settings.keys || {}) };
  settings.models = { ...(settings.models || {}) };
  settings.verified = { ...(settings.verified || {}) };
  let chats = readJSON(STORAGE_KEYS.chats, []);
  if (!Array.isArray(chats)) chats = [];
  let activeChatId = readJSON(STORAGE_KEYS.activeChat, null);
  if (activeChatId && !chats.some((c) => c.id === activeChatId)) activeChatId = null;

  const emit = (reason) => {
    for (const fn of listeners) {
      try { fn(reason); } catch { /* listener errors should not break the store */ }
    }
  };

  const persistSettings = () => writeJSON(STORAGE_KEYS.settings, settings);
  const persistChats = () => writeJSON(STORAGE_KEYS.chats, chats);
  const persistActive = () => writeJSON(STORAGE_KEYS.activeChat, activeChatId);

  return {
    // ---- subscriptions ----
    subscribe(fn) {
      listeners.add(fn);
      return () => listeners.delete(fn);
    },

    // ---- settings ----
    getSettings() {
      return settings;
    },
    updateSettings(patch) {
      settings = { ...settings, ...patch };
      persistSettings();
      emit('settings');
      return settings;
    },
    setKey(providerId, key) {
      const keys = { ...settings.keys, [providerId]: key };
      return this.updateSettings({ keys });
    },
    getKey(providerId) {
      return settings.keys[providerId] || '';
    },
    setModel(providerId, modelId) {
      const models = { ...settings.models, [providerId]: modelId };
      return this.updateSettings({ models });
    },
    getModel(providerId) {
      return settings.models[providerId] || '';
    },
    getVerifyState(providerId) {
      return (settings.verified && settings.verified[providerId]) || null;
    },
    setVerifyState(providerId, state) {
      const verified = { ...(settings.verified || {}), [providerId]: state };
      return this.updateSettings({ verified });
    },
    resetSettings() {
      settings = clone(DEFAULT_SETTINGS);
      persistSettings();
      emit('settings');
    },

    // ---- chats ----
    getChats() {
      return chats;
    },
    getActiveChatId() {
      return activeChatId;
    },
    setActiveChatId(id) {
      activeChatId = id && chats.some((c) => c.id === id) ? id : null;
      persistActive();
      emit('activeChat');
    },
    getChat(id) {
      return chats.find((c) => c.id === id) || null;
    },
    createChat(partial = {}) {
      const now = Date.now();
      const chat = {
        id: uid('chat'),
        title: partial.title || '',
        createdAt: now,
        updatedAt: now,
        provider: partial.provider || settings.provider,
        model: partial.model || '',
        mode: partial.mode || settings.mode,
        messages: partial.messages || [],
        pinned: false
      };
      chats = [chat, ...chats];
      activeChatId = chat.id;
      persistChats();
      persistActive();
      emit('chats');
      return chat;
    },
    updateChat(id, patch) {
      let updated = null;
      chats = chats.map((c) => {
        if (c.id !== id) return c;
        updated = { ...c, ...patch, updatedAt: Date.now() };
        return updated;
      });
      if (updated) {
        // Keep most recently updated first.
        chats = [...chats].sort((a, b) => (b.pinned ? 1 : 0) - (a.pinned ? 1 : 0) || b.updatedAt - a.updatedAt);
        persistChats();
        emit('chats');
      }
      return updated;
    },
    deleteChat(id) {
      chats = chats.filter((c) => c.id !== id);
      if (activeChatId === id) {
        activeChatId = chats.length ? chats[0].id : null;
        persistActive();
      }
      persistChats();
      emit('chats');
    },
    clearChats() {
      chats = [];
      activeChatId = null;
      persistChats();
      persistActive();
      emit('chats');
    },

    // ---- messages ----
    addMessage(chatId, message) {
      const msg = {
        id: message.id || uid('msg'),
        role: message.role,
        content: message.content || '',
        reasoning: message.reasoning || '',
        createdAt: message.createdAt || Date.now(),
        provider: message.provider || '',
        model: message.model || '',
        mode: message.mode || '',
        usage: message.usage || null,
        cost: message.cost ?? null,
        latencyMs: message.latencyMs ?? null,
        error: message.error || null,
        attachments: message.attachments || [],
        demo: !!message.demo
      };
      const chat = this.getChat(chatId);
      if (!chat) return null;
      const messages = [...chat.messages, msg];
      const patch = { messages };
      // Auto-title from the first user message.
      if (!chat.title && msg.role === 'user') patch.title = msg.content.replace(/\s+/g, ' ').trim().slice(0, 60) || 'New chat';
      this.updateChat(chatId, patch);
      return msg;
    },
    updateMessage(chatId, messageId, patch) {
      const chat = this.getChat(chatId);
      if (!chat) return null;
      let updated = null;
      const messages = chat.messages.map((m) => {
        if (m.id !== messageId) return m;
        updated = { ...m, ...patch };
        return updated;
      });
      if (updated) this.updateChat(chatId, { messages });
      return updated;
    },
    deleteMessagesFrom(chatId, messageId) {
      const chat = this.getChat(chatId);
      if (!chat) return;
      const idx = chat.messages.findIndex((m) => m.id === messageId);
      if (idx === -1) return;
      this.updateChat(chatId, { messages: chat.messages.slice(0, idx) });
    },

    // ---- backup ----
    exportAll() {
      return {
        app: 'DevClients AI',
        version: 1,
        exportedAt: new Date().toISOString(),
        settings,
        chats,
        activeChatId
      };
    },
    importAll(data) {
      if (!data || typeof data !== 'object') throw new Error('Invalid backup file');
      if (data.settings && typeof data.settings === 'object') {
        settings = { ...clone(DEFAULT_SETTINGS), ...data.settings };
        settings.keys = { ...(settings.keys || {}) };
        settings.models = { ...(settings.models || {}) };
        persistSettings();
      }
      if (Array.isArray(data.chats)) {
        chats = data.chats.filter((c) => c && c.id && Array.isArray(c.messages));
        persistChats();
      }
      activeChatId = chats.length ? (data.activeChatId && chats.some((c) => c.id === data.activeChatId) ? data.activeChatId : chats[0].id) : null;
      persistActive();
      emit('settings');
      emit('chats');
      emit('activeChat');
    },
    resetAll() {
      settings = clone(DEFAULT_SETTINGS);
      chats = [];
      activeChatId = null;
      persistSettings();
      persistChats();
      persistActive();
      emit('settings');
      emit('chats');
      emit('activeChat');
    }
  };
}
