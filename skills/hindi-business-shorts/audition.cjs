'use strict'
const fs=require('node:fs'),path=require('node:path')
const script=fs.readFileSync(path.join(__dirname,'references/voices.md'),'utf8').match(/“([^”]+)”/)[1]
const instructions='Read only the supplied Hindi text verbatim. Speak fluent conversational north Indian Hindi to one shopkeeper. Tell it as one connected story. Give बारह a quiet emphasis, pause after बाकी आठ, then ask the last question with genuine curiosity. No introduction or extra words.'
function key(){
 const k=process.env.OPENAI_API_KEY?.trim()
 if(!k)throw Error('OpenAI credential unavailable. No request sent.')
 return k
}
function wav(pcm){
 if(!pcm.length||pcm.length%2)throw Error('Incomplete PCM')
 const b=Buffer.alloc(44)
 b.write('RIFF');b.writeUInt32LE(pcm.length+36,4);b.write('WAVEfmt ',8);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(24000,24);b.writeUInt32LE(48000,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(pcm.length,40)
 return Buffer.concat([b,pcm])
}
async function run(){
 const [mode,voice='coral',out='audition.wav']=process.argv.slice(2)
 if(mode==='check'){
 const assert=require('node:assert/strict')
 assert(script.includes('बारह'));assert.equal(wav(Buffer.alloc(48000)).length,48044);assert.throws(()=>wav(Buffer.alloc(3)))
 require('ws');console.log('Offline checks passed. No API request.');return
 }
 if(!['realtime','speech'].includes(mode)||!['coral','marin','cedar'].includes(voice)||!out.endsWith('.wav')||fs.existsSync(out))throw Error('Use realtime or speech, coral/marin/cedar, and a new WAV path.')
 const headers={Authorization:'Bearer '+key()}
 let data
 if(mode==='speech'){
 const r=await fetch('https://api.openai.com/v1/audio/speech',{method:'POST',headers:{...headers,'Content-Type':'application/json'},redirect:'error',signal:AbortSignal.timeout(90000),body:JSON.stringify({model:'gpt-4o-mini-tts',voice,input:script,instructions,response_format:'wav'})})
 if(!r.ok)throw Error('Speech API HTTP '+r.status)
 data=Buffer.from(await r.arrayBuffer())
 }else{
 const WS=require('ws')
 data=await new Promise((resolve,reject)=>{
 const sock=new WS('wss://api.openai.com/v1/realtime?model=gpt-realtime-2.1-mini',{headers,followRedirects:false})
 const chunks=[]
 const stop=()=>{clearTimeout(timer);sock.terminate()}
 const fail=()=>{reject(Error('Realtime request incomplete. Check access and usage before retrying.'));stop()}
 const timer=setTimeout(fail,90000)
 sock.once('error',fail);sock.once('close',()=>{clearTimeout(timer);reject(Error('Realtime closed early'))})
 sock.on('open',()=>sock.send(JSON.stringify({type:'response.create',response:{output_modalities:['audio'],audio:{output:{voice,format:{type:'audio/pcm',rate:24000}}},instructions,input:[{type:'message',role:'user',content:[{type:'input_text',text:script}]}]}})))
 sock.on('message',raw=>{try{
 const e=JSON.parse(raw)
 if(e.type==='response.output_audio.delta')chunks.push(Buffer.from(e.delta,'base64'))
 if(e.type==='error')fail()
 if(e.type==='response.done'){if(e.response.status!=='completed')return fail();resolve(wav(Buffer.concat(chunks)));stop()}
 }catch{fail()}})
 })
 }
 if(data.length<=44||data.toString('ascii',0,4)!=='RIFF'||data.toString('ascii',8,12)!=='WAVE')throw Error('Invalid WAV')
 fs.writeFileSync(out,data,{flag:'wx',mode:0o600})
 console.log('Saved AI narration for listening review.')
}
run().catch(e=>{console.error(e.message);process.exitCode=1})
