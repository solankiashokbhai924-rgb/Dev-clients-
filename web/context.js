(function(root){
 'use strict';
 const encoder=new TextEncoder();
 // Build complete user/assistant pairs newest-first; never send an invalid overlong message.
 function buildContext(history, text, mode, provider){
  let messages=[{role:'user',content:text}];
  for(let i=history.length-2;i>=0 && messages.length<19;i-=2){
   const user=history[i],assistant=history[i+1];
   if(!user||!assistant||user.role!=='user'||assistant.role!=='assistant'||typeof user.content!=='string'||typeof assistant.content!=='string'||!user.content.trim()||!assistant.content.trim()||encoder.encode(user.content).length>12000||encoder.encode(assistant.content).length>12000)break;
   const candidate=[user,assistant,...messages];
   if(encoder.encode(JSON.stringify({mode,provider,messages:candidate})).length>60000)break;
   messages=candidate;
  }
  return messages;
 }
 if(typeof module!=='undefined'&&module.exports)module.exports={buildContext};else root.buildDevClientsContext=buildContext;
})(globalThis);
