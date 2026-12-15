const {test} = require('node:test');
const assert = require('node:assert/strict');
const {readEvents} = require('../web/stream.js');
function stream(chunks) {return new ReadableStream({start(c){for(const chunk of chunks)c.enqueue(chunk);c.close()}})}
test('SSE parser handles split UTF-8, mixed line endings and frames',async()=>{
 const bytes=new TextEncoder().encode('event: progress\r\ndata: {"stage":"વિચાર"}\r\n\r\nevent: result\ndata: {"answer":"ok"}\n\n');
 const chunks=[];for(let i=0;i<bytes.length;i+=3)chunks.push(bytes.slice(i,i+3));const result=[];await readEvents(stream(chunks),(name,data)=>result.push([name,data]));assert.deepEqual(result, [['progress',{stage:'વિચાર'}],['result',{answer:'ok'}]]);
});
test('SSE parser rejects incomplete and malformed streams',async()=>{
 for(const body of ['event: result\ndata: {"answer":"x"}', 'event: progress\ndata: {}\n\n','event: result\ndata: {bad}\n\n']) await assert.rejects(readEvents(stream([new TextEncoder().encode(body)]),()=>{}));
});
test('SSE parser accepts an error event',async()=>{let message;await readEvents(stream([new TextEncoder().encode('event: error\ndata: {"message":"failed"}\n\n')]),(name,data)=>{assert.equal(name,'error');message=data.message});assert.equal(message,'failed')});
