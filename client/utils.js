export function uid(prefix = 'id') {
  const rnd = Math.random().toString(36).slice(2, 10);
  return `${prefix}_${Date.now().toString(36)}_${rnd}`;
}

export function clamp(n, min, max) {
  return Math.min(max, Math.max(min, n));
}

export function formatTime(ts, locale = 'en') {
  try {
    return new Intl.DateTimeFormat(locale === 'gu' ? 'gu-IN' : undefined, {
      hour: '2-digit',
      minute: '2-digit'
    }).format(new Date(ts));
  } catch {
    return '';
  }
}

export function formatDay(ts, locale = 'en') {
  try {
    return new Intl.DateTimeFormat(locale === 'gu' ? 'gu-IN' : undefined, {
      day: 'numeric',
      month: 'short'
    }).format(new Date(ts));
  } catch {
    return '';
  }
}

export function formatNumber(n, locale = 'en') {
  try {
    return new Intl.NumberFormat(locale === 'gu' ? 'gu-IN' : 'en-US').format(Math.round(n || 0));
  } catch {
    return String(Math.round(n || 0));
  }
}

export function formatCost(usd) {
  if (usd === null || usd === undefined || Number.isNaN(usd)) return '—';
  if (usd === 0) return '$0.00';
  if (usd < 0.0001) return '<$0.0001';
  if (usd < 0.01) return `$${usd.toFixed(5)}`;
  return `$${usd.toFixed(4)}`;
}

export function truncate(str, len = 48) {
  const s = String(str || '').replace(/\s+/g, ' ').trim();
  return s.length > len ? `${s.slice(0, len - 1)}…` : s;
}

export function debounce(fn, ms = 200) {
  let t;
  return (...args) => {
    clearTimeout(t);
    t = setTimeout(() => fn(...args), ms);
  };
}

/** Parse env-like placeholders is not needed; simple deep-clone for plain JSON state. */
export function clone(obj) {
  return JSON.parse(JSON.stringify(obj));
}

export function prefersReducedMotion() {
  return typeof window !== 'undefined' && window.matchMedia
    ? window.matchMedia('(prefers-reduced-motion: reduce)').matches
    : false;
}

export function isMobile() {
  return typeof window !== 'undefined' && window.matchMedia
    ? window.matchMedia('(max-width: 860px)').matches
    : false;
}

/** Detect language of text for the code-block badge fallback. */
export function guessLang(code) {
  const c = String(code || '');
  if (/^\s*def\s+\w+\s*\(/m.test(c) || (/^\s*(import|from)\s+\w+/m.test(c) && /print\(|:\s*$/m.test(c))) return 'python';
  if (/^\s*#include\s*</m.test(c)) return 'cpp';
  if (/^\s*(const|let|var|function|=>|import .* from)/m.test(c)) return 'javascript';
  if (/^\s*(SELECT|INSERT|UPDATE|CREATE TABLE)\b/im.test(c)) return 'sql';
  if (/^\s*(<\w+[\s>]|<!DOCTYPE)/im.test(c)) return 'html';
  if (/\{[\s\S]*[\w-]+\s*:\s*[^;{}]+;?\s*\}/.test(c) && !/=>|function\s|const\s|let\s|var\s/.test(c)) return 'css';
  return 'plaintext';
}
