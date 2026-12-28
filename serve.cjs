const http=require('http'), fs=require('fs'), path=require('path'), {execFile}=require('child_process')
const files={'/connect':'CONNECT.md','/water':'water.html','/water.mp4':'films/water.mp4','/water.jpg':'films/water.jpg','/water.vtt':'films/water.vtt','/story.json':'engines/water/story.json','/':'studio.html','/film.mp4':'films/night-watch.mp4','/poster.jpg':'films/cover.jpg','/Radio-Studio.zip':'Radio-Studio.zip','/guide':'README.md'}
let busy=false
function serve(q,r){
 const u=q.url.split('?')[0].slice('/studio'.length)
 if(!u){r.writeHead(302,{Location:'/studio/'});return r.end()}
 if(u==='/plan'&&q.method==='POST'){
  if(busy||q.headers['content-type']!=='application/json'){r.writeHead(429);return r.end()}
  let b='';q.on('data',c=>{b+=c;if(b.length>4096)q.destroy()})
  q.on('end',()=>{busy=true;let p=execFile(path.join(__dirname,'.venv/bin/python'),['-c','import sys,json,director; print(json.dumps(director.plan_video(**json.load(sys.stdin))))'],{cwd:__dirname,timeout:12000},(e,out)=>{busy=false;r.writeHead(e?400:200,{'Content-Type':'application/json'});r.end(e?'{}':out)})
  p.stdin.end(b)});return
 }
 const job=/^\/renders\/[a-f0-9]{32}\.mp4$/.test(u)
 if(!job&&!Object.hasOwn(files,u)){r.writeHead(404);return r.end()}
 const file=path.join(__dirname,job?u.slice(1):files[u]);if(!fs.existsSync(file)){r.writeHead(404);return r.end()}
 const size=fs.statSync(file).size,m=/^bytes=(\d+)-(\d*)$/.exec(q.headers.range||''),start=m?+m[1]:0,end=m&&m[2]?Math.min(+m[2],size-1):size-1
 if(start>end){r.writeHead(416);return r.end()}
 if(m)r.setHeader('Content-Range','bytes '+start+'-'+end+'/'+size)
 const types={vtt:'text/vtt',json:'application/json',html:'text/html; charset=utf-8',jpg:'image/jpeg',mp4:'video/mp4',zip:'application/zip',md:'text/plain; charset=utf-8'}
 r.writeHead(m?206:200,{'Content-Type':types[path.extname(file).slice(1)],'Accept-Ranges':'bytes','Content-Length':end-start+1})
 if(q.method==='HEAD')return r.end()
 fs.createReadStream(file,{start,end}).pipe(r)
}
module.exports=serve
if(require.main===module)http.createServer(serve).listen(3060,'127.0.0.1')
