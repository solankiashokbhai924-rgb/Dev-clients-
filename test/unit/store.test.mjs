import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import { createStore, DEFAULT_SETTINGS, STORAGE_KEYS } from '../../client/store.js';

function memoryStorage(initial = {}) {
  const map = new Map(Object.entries(initial));
  return {
    getItem: (k) => (map.has(k) ? map.get(k) : null),
    setItem: (k, v) => map.set(k, String(v)),
    removeItem: (k) => map.delete(k),
    _dump: () => Object.fromEntries(map)
  };
}

describe('store: settings', () => {
  test('starts with defaults', () => {
    const store = createStore(memoryStorage());
    assert.equal(store.getSettings().provider, 'openai');
    assert.equal(store.getSettings().mode, 'coder');
    assert.deepEqual(store.getSettings().keys, {});
    assert.equal(store.getSettings().temperature, DEFAULT_SETTINGS.temperature);
  });

  test('keys and models are stored per provider and persisted', () => {
    const storage = memoryStorage();
    const store = createStore(storage);
    store.setKey('openai', 'sk-1');
    store.setKey('anthropic', 'sk-ant-2');
    store.setModel('openai', 'gpt-6.3-astra');
    assert.equal(store.getKey('openai'), 'sk-1');
    assert.equal(store.getKey('gemini'), '');
    assert.equal(store.getModel('openai'), 'gpt-6.3-astra');
    const saved = JSON.parse(storage.getItem(STORAGE_KEYS.settings));
    assert.equal(saved.keys.anthropic, 'sk-ant-2');
    assert.equal(saved.models.openai, 'gpt-6.3-astra');
  });

  test('reload from storage merges with defaults', () => {
    const storage = memoryStorage({
      [STORAGE_KEYS.settings]: JSON.stringify({ provider: 'gemini', keys: { gemini: 'AIza-1' } })
    });
    const store = createStore(storage);
    assert.equal(store.getSettings().provider, 'gemini');
    assert.equal(store.getKey('gemini'), 'AIza-1');
    assert.equal(store.getSettings().mode, 'coder');
    assert.equal(store.getSettings().theme, 'dark');
  });

  test('corrupt storage falls back to defaults', () => {
    const storage = memoryStorage({ [STORAGE_KEYS.settings]: '{not json', [STORAGE_KEYS.chats]: 'oops' });
    const store = createStore(storage);
    assert.deepEqual(store.getChats(), []);
    assert.equal(store.getSettings().provider, 'openai');
  });

  test('works when storage throws (private mode)', () => {
    const throwing = {
      getItem() { throw new Error('blocked'); },
      setItem() { throw new Error('blocked'); },
      removeItem() { throw new Error('blocked'); }
    };
    const store = createStore(throwing);
    assert.equal(store.getSettings().provider, 'openai');
    store.updateSettings({ provider: 'anthropic' });
    assert.equal(store.getSettings().provider, 'anthropic');
    const chat = store.createChat();
    assert.ok(chat.id);
  });

  test('subscribers are notified on settings changes', () => {
    const store = createStore(memoryStorage());
    const reasons = [];
    const unsub = store.subscribe((r) => reasons.push(r));
    store.updateSettings({ theme: 'light' });
    assert.deepEqual(reasons, ['settings']);
    unsub();
    store.updateSettings({ theme: 'dark' });
    assert.deepEqual(reasons, ['settings']);
  });
});

describe('store: chats and messages', () => {
  test('creating a chat makes it active and persists', () => {
    const storage = memoryStorage();
    const store = createStore(storage);
    const chat = store.createChat({ provider: 'openai', model: 'gpt-6.2-sol' });
    assert.equal(store.getActiveChatId(), chat.id);
    assert.equal(store.getChats().length, 1);
    assert.equal(JSON.parse(storage.getItem(STORAGE_KEYS.activeChat)), chat.id);
  });

  test('adding a first user message auto-titles the chat', () => {
    const store = createStore(memoryStorage());
    const chat = store.createChat();
    store.addMessage(chat.id, { role: 'user', content: 'Build me a SaaS billing dashboard with Stripe subscriptions and invoices' });
    const updated = store.getChat(chat.id);
    assert.equal(updated.title.length, 60);
    assert.ok(updated.title.startsWith('Build me a SaaS'));
  });

  test('updateMessage patches in place and bumps updatedAt', async () => {
    const store = createStore(memoryStorage());
    const chat = store.createChat();
    const msg = store.addMessage(chat.id, { role: 'assistant', content: 'partial' });
    const before = store.getChat(chat.id).updatedAt;
    await new Promise((r) => setTimeout(r, 5));
    store.updateMessage(chat.id, msg.id, { content: 'final', usage: { input: 1, output: 2 } });
    const after = store.getChat(chat.id);
    assert.equal(after.messages[0].content, 'final');
    assert.deepEqual(after.messages[0].usage, { input: 1, output: 2 });
    assert.ok(after.updatedAt >= before);
  });

  test('deleteMessagesFrom removes the target and everything after', () => {
    const store = createStore(memoryStorage());
    const chat = store.createChat();
    store.addMessage(chat.id, { role: 'user', content: 'one' });
    const two = store.addMessage(chat.id, { role: 'assistant', content: 'two' });
    store.addMessage(chat.id, { role: 'user', content: 'three' });
    store.deleteMessagesFrom(chat.id, two.id);
    assert.deepEqual(store.getChat(chat.id).messages.map((m) => m.content), ['one']);
  });

  test('chats are sorted by most recently updated; deleting the active chat selects another', () => {
    const store = createStore(memoryStorage());
    const a = store.createChat({ title: 'A' });
    const b = store.createChat({ title: 'B' });
    assert.equal(store.getChats()[0].id, b.id);
    store.deleteChat(b.id);
    assert.equal(store.getChats().length, 1);
    assert.equal(store.getActiveChatId(), a.id);
    store.deleteChat(a.id);
    assert.equal(store.getActiveChatId(), null);
  });

  test('setActiveChatId ignores unknown chats', () => {
    const store = createStore(memoryStorage());
    const chat = store.createChat();
    store.setActiveChatId('does-not-exist');
    assert.equal(store.getActiveChatId(), null);
    store.setActiveChatId(chat.id);
    assert.equal(store.getActiveChatId(), chat.id);
  });

  test('clearChats empties everything', () => {
    const store = createStore(memoryStorage());
    store.createChat();
    store.createChat();
    store.clearChats();
    assert.equal(store.getChats().length, 0);
    assert.equal(store.getActiveChatId(), null);
  });

  test('chats survive a reload from storage', () => {
    const storage = memoryStorage();
    const s1 = createStore(storage);
    const chat = s1.createChat({ title: 'Persisted' });
    s1.addMessage(chat.id, { role: 'user', content: 'hello' });
    const s2 = createStore(storage);
    assert.equal(s2.getChats().length, 1);
    assert.equal(s2.getChats()[0].title, 'Persisted');
    assert.equal(s2.getChats()[0].messages[0].content, 'hello');
    assert.equal(s2.getActiveChatId(), chat.id);
  });
});

describe('store: export / import / reset', () => {
  test('export includes everything and import restores it', () => {
    const s1 = createStore(memoryStorage());
    s1.setKey('openai', 'sk-secret');
    s1.updateSettings({ mode: 'debug' });
    const chat = s1.createChat({ title: 'Exported' });
    s1.addMessage(chat.id, { role: 'user', content: 'hi' });
    const dump = s1.exportAll();

    const s2 = createStore(memoryStorage());
    s2.importAll(JSON.parse(JSON.stringify(dump)));
    assert.equal(s2.getKey('openai'), 'sk-secret');
    assert.equal(s2.getSettings().mode, 'debug');
    assert.equal(s2.getChats()[0].title, 'Exported');
    assert.equal(s2.getActiveChatId(), chat.id);
  });

  test('importAll rejects junk without throwing away existing state', () => {
    const store = createStore(memoryStorage());
    store.createChat({ title: 'Keep me' });
    assert.throws(() => store.importAll(null), /Invalid backup/);
    assert.equal(store.getChats().length, 1);
  });

  test('importAll ignores malformed chat entries', () => {
    const store = createStore(memoryStorage());
    store.importAll({ chats: [{ id: 'ok', messages: [] }, { id: 'bad' }, null, { messages: [] }] });
    assert.equal(store.getChats().length, 1);
    assert.equal(store.getChats()[0].id, 'ok');
  });

  test('resetAll wipes settings and chats', () => {
    const storage = memoryStorage();
    const store = createStore(storage);
    store.setKey('openai', 'sk-1');
    store.createChat();
    store.resetAll();
    assert.deepEqual(store.getChats(), []);
    assert.equal(store.getKey('openai'), '');
    assert.equal(store.getActiveChatId(), null);
  });

describe('verification state', () => {
  test('stores and returns per-provider verification state', () => {
    const s = createStore(memoryStorage());
    assert.equal(s.getVerifyState('openai'), null);
    s.setVerifyState('openai', { ok: true, key: 'sk-tes:8:', at: 1, latencyMs: 42 });
    assert.equal(s.getVerifyState('openai').ok, true);
    assert.equal(s.getVerifyState('openai').latencyMs, 42);
    assert.equal(s.getVerifyState('anthropic'), null);
  });
  test('resetSettings clears verification state', () => {
    const s = createStore(memoryStorage());
    s.setVerifyState('gemini', { ok: true, key: 'AIza-t:8:', at: 1 });
    s.resetSettings();
    assert.equal(s.getVerifyState('gemini'), null);
  });
  test('verified map is persisted across store instances', () => {
    const storage = memoryStorage();
    createStore(storage).setVerifyState('custom', { ok: true, key: '::http://x', at: 2 });
    assert.equal(createStore(storage).getVerifyState('custom').ok, true);
  });
});
});
