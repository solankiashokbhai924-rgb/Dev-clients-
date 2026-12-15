(function (root) {
  'use strict';
  // Read bounded SSE frames; TextDecoder streaming preserves split UTF-8 sequences.
  async function readEvents(stream, onEvent) {
    if (!stream) throw new Error('Streaming is unavailable.');
    const reader = stream.getReader(), decoder = new TextDecoder();
    let buffer = '', completed = false;
    function frame(block) {
      let name = 'message', data = [];
      for (const line of block.split(/\r?\n/)) {
        if (line.startsWith('event:')) name = line.slice(6).trim();
        else if (line.startsWith('data:')) data.push(line.slice(5).replace(/^ /, ''));
      }
      if (!data.length) return;
      let value; try { value = JSON.parse(data.join('\n')); } catch { throw new Error('Invalid streaming response.'); }
      if (name === 'result' || name === 'error') completed = true;
      onEvent(name, value);
    }
    try {
      while (true) {
        const {done, value} = await reader.read();
        buffer += decoder.decode(value || new Uint8Array(), {stream: !done});
        if (buffer.length > 2 * 1024 * 1024) throw new Error('Streaming response is too large.');
        let match; while ((match = /\r?\n\r?\n/.exec(buffer))) { const block = buffer.slice(0, match.index); buffer = buffer.slice(match.index + match[0].length); frame(block); }
        if (done) break;
      }
      if (buffer.trim()) throw new Error('Incomplete streaming response.');
      if (!completed) throw new Error('Connection closed before the answer was ready.');
    } finally { reader.releaseLock(); }
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = {readEvents};
  else root.readDevClientsEvents = readEvents;
})(globalThis);
