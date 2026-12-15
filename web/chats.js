(function(root){
 'use strict';
 const KEY='devclients.private.chats.v1';
 // Treat saved local storage as untrusted, including data written by older versions.
 function validate(value){
  if(!Array.isArray(value)||value.length>20)return [];
  return value.filter(c=>c&&typeof c.id==='string'&&c.id.length<=40&&typeof c.title==='string'&&c.title.length<=100&&Array.isArray(c.history)&&c.history.length<=40&&Array.isArray(c.transcript)&&c.transcript.length<=80&&c.history.every(m=>m&&['user','assistant'].includes(m.role)&&typeof m.content==='string'&&m.content.length<=50000)&&c.transcript.every(m=>m&&['user','assistant','error'].includes(m.role)&&typeof m.content==='string'&&m.content.length<=50000&&(!m.stages||Array.isArray(m.stages)&&m.stages.length<=5&&m.stages.every(s=>s&&typeof s.name==='string'&&s.name.length<=100&&typeof s.content==='string'&&s.content.length<=50000))));
 }
 function load(storage){try{const text=storage.getItem(KEY);if(!text||text.length>500000)return [];return validate(JSON.parse(text))}catch{return []}}
 function save(storage,chats){try{const text=JSON.stringify(chats.map(c=>({...c,history:c.history.slice(-40),transcript:c.transcript.slice(-80)})));if(text.length>500000)return false;storage.setItem(KEY,text);return true}catch{return false}}
 function clear(storage){try{storage.removeItem(KEY);return true}catch{return false}}
 if(typeof module!=='undefined'&&module.exports)module.exports={KEY,validate,load,save,clear};else root.devChats={load,save,clear};
})(globalThis);
