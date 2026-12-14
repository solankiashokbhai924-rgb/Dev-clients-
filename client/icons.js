/**
 * Inline SVG icon set (crisp at all sizes, no emoji-font dependency).
 * Stroke icons adapt to currentColor; filled icons use currentColor too.
 */

const S = (body, { size = 18, viewBox = '0 0 24 24', fill = 'none', stroke = 'currentColor', strokeWidth = 2, extra = '' } = {}) =>
  `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="${viewBox}" fill="${fill}" stroke="${stroke}" stroke-width="${strokeWidth}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" ${extra}>${body}</svg>`;

const ICONS = {
  plus: (o) => S('<path d="M12 5v14M5 12h14"/>', o),
  search: (o) => S('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>', o),
  settings: (o) => S('<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .34 1.87l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.7 1.7 0 0 0-1.87-.34 1.7 1.7 0 0 0-1 1.55V21a2 2 0 1 1-4 0v-.09a1.7 1.7 0 0 0-1-1.55 1.7 1.7 0 0 0-1.87.34l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.7 1.7 0 0 0 .34-1.87 1.7 1.7 0 0 0-1.55-1H3a2 2 0 1 1 0-4h.09a1.7 1.7 0 0 0 1.55-1 1.7 1.7 0 0 0-.34-1.87l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.7 1.7 0 0 0 1.87.34h.01a1.7 1.7 0 0 0 1-1.55V3a2 2 0 1 1 4 0v.09a1.7 1.7 0 0 0 1 1.55 1.7 1.7 0 0 0 1.87-.34l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.7 1.7 0 0 0-.34 1.87v.01a1.7 1.7 0 0 0 1.55 1H21a2 2 0 1 1 0 4h-.09a1.7 1.7 0 0 0-1.55 1Z"/>', o),
  globe: (o) => S('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>', o),
  menu: (o) => S('<path d="M4 6h16M4 12h16M4 18h16"/>', o),
  close: (o) => S('<path d="M6 6l12 12M18 6 6 18"/>', o),
  chevronDown: (o) => S('<path d="m6 9 6 6 6-6"/>', o),
  shield: (o) => S('<path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6L12 3Z"/><path d="m9 12 2 2 4-4"/>', { ...o, strokeWidth: 2.2 }),
  key: (o) => S('<circle cx="7.5" cy="15.5" r="4"/><path d="m10.5 12.5 8-8M16 7l3 3M13.5 9.5l2 2"/>', o),
  play: (o) => S('<path d="M7 5.5v13l11-6.5-11-6.5Z" fill="currentColor" stroke="none"/>', o),
  lock: (o) => S('<rect x="4.5" y="10.5" width="15" height="10" rx="2.5"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/>', o),
  zap: (o) => S('<path d="M13 2 4.5 13.5H11L10 22l9-12h-6.5L13 2Z"/>', o),
  code: (o) => S('<path d="m8 6-5 6 5 6M16 6l5 6-5 6M13.5 4l-3 16"/>', o),
  checkCircle: (o) => S('<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.6 2.6L16 9.5"/>', o),
  paperclip: (o) => S('<path d="m20 11.5-8.2 8.2a5 5 0 0 1-7.1-7.1L13 4.3a3.4 3.4 0 0 1 4.8 4.8l-8.3 8.3a1.8 1.8 0 0 1-2.5-2.5l7.7-7.7"/>', o),
  send: (o) => S('<path d="M21 3 10.5 13.5M21 3l-6.5 18-4-7.5L3 9.5 21 3Z"/>', o),
  stop: (o) => S('<rect x="6" y="6" width="12" height="12" rx="2.5" fill="currentColor" stroke="none"/>', o),
  copy: (o) => S('<rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M5 15V6.5A2.5 2.5 0 0 1 7.5 4H15"/>', { ...o, size: o?.size || 14 }),
  download: (o) => S('<path d="M12 4v11M7.5 10.5 12 15l4.5-4.5M5 19h14"/>', { ...o, size: o?.size || 14 }),
  refresh: (o) => S('<path d="M20 11a8 8 0 0 0-14.3-4.6L4 8M4 4v4h4M4 13a8 8 0 0 0 14.3 4.6L20 16M20 20v-4h-4"/>', { ...o, size: o?.size || 14 }),
  trash: (o) => S('<path d="M4 7h16M9.5 7V5a1.5 1.5 0 0 1 1.5-1.5h2A1.5 1.5 0 0 1 14.5 5v2M6.5 7l1 12.5a1.5 1.5 0 0 0 1.5 1.5h6a1.5 1.5 0 0 0 1.5-1.5L17.5 7"/>', { ...o, size: o?.size || 14 }),
  sparkle: (o) => S('<path d="M12 3c.7 4.6 2.4 6.3 7 7-4.6.7-6.3 2.4-7 7-.7-4.6-2.4-6.3-7-7 4.6-.7 6.3-2.4 7-7Z" fill="currentColor" stroke="none"/><path d="M19 15.5c.3 1.9 1 2.6 2.9 2.9-1.9.3-2.6 1-2.9 2.9-.3-1.9-1-2.6-2.9-2.9 1.9-.3 2.6-1 2.9-2.9Z" fill="currentColor" stroke="none"/>', o),
  bug: (o) => S('<rect x="8" y="7" width="8" height="12" rx="4"/><path d="M8 11H4M8 15H4M16 11h4M16 15h4M9 7 7.5 4.5M15 7l1.5-2.5M9.5 19 8 21M14.5 19l1.5 2"/>', o),
  layers: (o) => S('<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 12.5 9 5 9-5M3 17l9 5 9-5" opacity=".55"/>', o),
  searchCheck: (o) => S('<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5M8.5 11l1.8 1.8 3.2-3.6"/>', o),
  graduation: (o) => S('<path d="m2 9.5 10-5 10 5-10 5-10-5Z"/><path d="M6 12v5c1.8 1.4 3.8 2 6 2s4.2-.6 6-2v-5M22 9.5V15"/>', o),
  sparkles: (o) => S('<path d="M11 3c.6 3.9 2 5.3 5.9 5.9-3.9.6-5.3 2-5.9 5.9-.6-3.9-2-5.3-5.9-5.9C9 8.3 10.4 6.9 11 3Z" fill="currentColor" stroke="none"/><path d="M18.5 13.5c.3 2 1 2.7 3 3-2 .3-2.7 1-3 3-.3-2-1-2.7-3-3 2-.3 2.7-1 3-3Z" fill="currentColor" stroke="none"/><circle cx="5" cy="18" r="1.6" fill="currentColor" stroke="none"/>', o),
  folder: (o) => S('<path d="M3 7.5A2.5 2.5 0 0 1 5.5 5H9l2 2.5h7.5A2.5 2.5 0 0 1 21 10v7.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 17.5v-10Z"/>', o),
  alert: (o) => S('<path d="M12 3.5 2.5 20h19L12 3.5Z"/><path d="M12 10v4.5M12 17.2v.1"/>', { ...o, strokeWidth: 2.1 }),
  brain: (o) => S('<path d="M9.5 4.5a3 3 0 0 0-3 3 3 3 0 0 0-2 5.2 3 3 0 0 0 2 5.1 3 3 0 0 0 4.5 2.2V6a3 3 0 0 0-1.5-1.5ZM14.5 4.5a3 3 0 0 1 3 3 3 3 0 0 1 2 5.2 3 3 0 0 1-2 5.1 3 3 0 0 1-4.5 2.2V6a3 3 0 0 1 1.5-1.5Z"/>', o),
  upload: (o) => S('<path d="M12 16V5M7.5 9.5 12 5l4.5 4.5M5 19h14"/>', o),
  sun: (o) => S('<circle cx="12" cy="12" r="4"/><path d="M12 2v2.5M12 19.5V22M4.9 4.9l1.8 1.8M17.3 17.3l1.8 1.8M2 12h2.5M19.5 12H22M4.9 19.1l1.8-1.8M17.3 6.7l1.8-1.8"/>', o),
  message: (o) => S('<path d="M21 12a8 8 0 0 1-8 8H4l2.2-3.3A8 8 0 1 1 21 12Z"/>', o)
};

const MODE_ICONS = {
  coder: 'zap',
  debug: 'bug',
  architect: 'layers',
  review: 'searchCheck',
  teacher: 'graduation',
  general: 'sparkles'
};

export function icon(name, opts = {}) {
  const fn = ICONS[name];
  return fn ? fn({ size: opts.size || 18, ...opts }) : '';
}

export function iconForMode(modeId, opts = {}) {
  return icon(MODE_ICONS[modeId] || 'sparkle', opts);
}

/** Replace static markup icons: <span data-icon="play" data-icon-size="16"></span> */
export function hydrateIcons(root = document) {
  root.querySelectorAll('[data-icon]').forEach((node) => {
    if (node.dataset.iconDone === '1') return;
    const size = Number(node.dataset.iconSize) || 18;
    node.innerHTML = icon(node.dataset.icon, { size });
    node.dataset.iconDone = '1';
    node.style.display = 'inline-flex';
    node.style.alignItems = 'center';
    node.style.justifyContent = 'center';
  });
}
