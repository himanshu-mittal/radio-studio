const pup=require('puppeteer-core'),fs=require('fs');
(async()=>{
let browser=await pup.launch({executablePath:process.env.CHROME||'/usr/bin/chromium',args:['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']})
try{
let page=await browser.newPage()
page.on('pageerror',e=>console.error(e.message))
await page.setContent(fs.readFileSync('index.html','utf8').split('<script')[0]);for(let path of ['gsap.min.js','compose.js'])await page.addScriptTag({path})
let test=process.argv.length==2
for(let i of test?[0,3,5,8,11,13,18,22,26,31,36,41,44,46,49,53,55,58,61,64,70,75,78,83]:Array.from({length:223},(_,i)=>i)){
let jpeg=await page.evaluate(async t=>{
 window.__timelines.main.seek(t,false)
 let src=document.querySelector('svg'),svg=src.cloneNode(false);for(let x of src.children)if(x.style.opacity==='1'||!x.hasAttribute('opacity')) svg.append(x.cloneNode(true))
 svg.setAttribute('style','font-family:DejaVu Sans;font-weight:900;white-space:pre')
 for(let el of [...svg.children])if(el.style.opacity==='0'||(!el.style.opacity&&el.getAttribute('opacity')==='0'))el.remove()
 let im=new Image(),url=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}))
 im.src=url;await im.decode()
 let c=document.createElement('canvas');c.width=1080;c.height=1920;c.getContext('2d').drawImage(im,0,0);URL.revokeObjectURL(url)
 return c.toDataURL('image/jpeg',.93).split(',')[1]
},test?i+.01:56+(i+.5)/24)
let data=Buffer.from(jpeg,'base64')
if(test)fs.writeFileSync('runs/frame'+String(i).padStart(2,'0')+'.jpg',data)
else if(!process.stdout.write(data))await new Promise(r=>process.stdout.once('drain',r))
}
}finally{await browser.close()}
})()
