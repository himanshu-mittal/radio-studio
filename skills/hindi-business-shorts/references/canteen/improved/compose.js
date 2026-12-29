const ink='#3a2723', paper='#fff7df', red='#bb4733', teal='#348171', gold='#ffc950',skin='#e9aa76'
const g=(x,y,s,b,c='',a=0)=>`<g transform="translate(${x} ${y}) scale(${s}) rotate(${a})"><g class="${c}">${b}</g></g>`
const p=(d,f='none',w=4)=>`<path d="${d}" fill="${f}" stroke-width="${w}"/>`
const e=(x,y,r,f,h=r,w=4)=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${h}" fill="${f}" stroke-width="${w}"/>`
const r=(x,y,w,h,f,b=6,l=4)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" rx="${b}" stroke-width="${l}"/>`
const t=(x,y,z,a,f=ink,w=0)=>`<text x="${x}" y="${y}" font-size="${z}" fill="${f}" stroke-width="${w}" paint-order="stroke" text-anchor="middle">${a}</text>`
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
function face(k,happy=false){
let m=k==0,b=k==2,c=[teal,gold,'#72b9ef',red][k],a=b?'#c6784e':skin
let hair=m?e(56,-49,37,ink)+e(0,-17,82,ink,79):r(-69,-79,139,98,ink,42)
let shirt=p('M-112 262 L-99 131 Q-98 80 -24 74 H24 Q98 80 99 131 L112 262Z',c)+r(-21,45,42,59,a,17)+p('M-62 114 L-55 215 M62 114 L55 215')
if(m)shirt+=p('M41 76 Q-13 143 -96 158 L-98 229 Q30 190 79 90Z',red)+p('M52 80 Q-6 150 -95 169 L-96 182 Q0 165 62 84Z',gold,2)+e(-37,175,6,gold,6,1)
else shirt+=p('M-27 75L0 107L-26 130L-48 81Z M27 75L0 107L26 130L48 81Z',paper)+p('M0 107V258',ink,2)
let head=hair+e(-66,9,15,a,21)+e(66,9,15,a,21)+r(-65,-67,130,139,a,56)+p(m?'M-68 2Q-76 -111 15 -82 Q80 -87 65 2 Q53 -20 12 -51 Q-15 -21 -68 2':'M-67 8Q-73 -24 -71 -43Q-101 -65 -75 -87 Q-53 -75 -27 -91 Q40 -115 49 -74Q86 -71 65 6L47 -35Q-4 -21 -51 -34Z',ink)
head+=g(0,0,1,[-1,1].map(i=>e(27*i,5,16,'white',20,3)+e(27*i+(m?5:-5),6,8,ink,12,0)+e(27*i+1,2,3,'white',3,0)).join(''),'eyes')
head+=p(happy?'M-44 -19Q-30 -29 -14 -20 M14 -20Q29 -30 44 -19':'M-46 -16L-15 -24 M14 -21Q28 -31 44 -25','none',6)+p('M0 9l-6 13 9 2','none',3)+p(happy?'M-19 36Q0 41 19 35 Q0 63 -19 36Z':'M-13 46Q-4 35 12 41',happy?'white':'none',3)
if(m)head+=e(0,-19,5,red,5,1)+e(-69,32,9,gold)+e(69,32,9,gold)+e(13,21,4,gold,4,1)
if(b)head+=p('M0 28Q-19 19 -39 41Q-17 43 0 34 Q17 43 39 41Q19 19 0 28',ink)
return shirt+g(0,0,1,head,'nod')
}
const ticket=g(0,0,1,r(-34,-45,68,90,paper)+t(0,-20,10,'TOKEN')+p('M-28 -11H28','none',2)+t(0,27,34,'17'),' ',9)
const bag=p('M-25 -25Q-29 -105 0 -94Q28 -101 26 -25','none',8)+p('M-50 -52H50L59 53H-59Z','#efae60')+p('M31 -51L37 52H59L50 -51Z','#c16c40')+e(-8,1,28,paper)+t(-8,10,25,17)
const bowl=(f)=>e(0,37,80,'#a4533e',10,0)+p('M-78 -9Q-72 41 0 39Q72 41 78 -9Z',paper)+e(0,-9,78,'white',25)+e(0,-7,67,f,18,2)+rep(9,i=>e(i*12-48,-7+7*Math.sin(i*4),7,i%3?'#ffbc47':'#348456',4,1))
const clock=e(0,0,78,red)+e(0,0,68,paper)+rep(12,i=>g(0,0,1,r(-2,-62,4,10,ink,0,0),'',i*30))+p('M0 0L22 -36','none',8)+g(0,0,1,p('M0 0V-55','none',5),'hand')+e(0,0,6,gold)
const defs=`<defs>
<linearGradient id="room" x2=".2" y2="1"><stop stop-color="#fff4d3"/><stop offset="1" stop-color="#c8d9bc"/></linearGradient>
<linearGradient id="wood" x2="0" y2="1"><stop stop-color="#c58954"/><stop offset="1" stop-color="#795039"/></linearGradient>
<radialGradient id="light"><stop stop-color="#fffed4" stop-opacity=".66"/><stop offset="1" stop-color="#fff6c6" stop-opacity="0"/></radialGradient>
</defs>`
const jar=(col)=>r(-13,-29,26,29,col,4,1.7)+r(-14,-34,28,6,'#b06f43',2,1.5)+r(-12,-23,24,13,paper,0,0)+e(0,-17,4,col,4,1)
const windowPane=r(248,223,277,299,'#bce1e1',4,4)+rep(5,i=>g(252+53*i,467-i%3*21,1,r(0,-121,54,180,['#c0c4ac','#f0c696','#d2b79e'][i%3],0,1)+rep(3,j=>r(9,-110+j*35,22,21,'#729593',1,1))))+rep(18,i=>e(250+i*16,401+24*Math.sin(i*5),27,i%2?'#93af73':'#688e6c',27,0))+rep(4,i=>r(252+i*86,225,6,290,'#977353',0,1))+r(251,330,271,6,'#977353',0,1)
const shelf=rep(2,j=>g(0,333+j*84,1,r(-5,-1,217,10,'#905d40',0,2)+rep(5,i=>g(15+i*40,0,1+i%3*.23,jar(['#bc583b','#91a97a','#eeb757'][(i+j)%3])))))
const interior=r(0,0,540,960,'url(#room)',0,0)+windowPane+shelf+r(0,447,540,100,'#9ab4a0',0,2)+rep(15,i=>p('M'+i*40+' 447v90','#fff',.65))+p('M0 487H540','none',1)+r(0,511,540,33,'#8c5941',0,2)+g(70,475,.58,bowl('#d56c27'))+r(226,190,16,345,'#865939',0,2)+g(244,201,1,r(0,0,304,326,'#668b7e',0,2)+rep(15,i=>r(0,22*i,304,20,'#6a9686',2,1)),'blind')
const topBar=r(-4,-5,549,103,'#704734',3,2)+rep(14,i=>r(i*40,-1,40,102,i%2?'#de7956':paper,17,2))+r(-2,126,545,79,'#996040',0,3)+r(-5,122,551,9,'#e7b575',0,2)+r(15,135,211,59,teal,5,2)+t(120,171,18,'MEENA KI RASOI',paper)+p('M0 69 Q245 178 540 68','none',2)+rep(10,i=>g(24+i*55,71+50*Math.sin(i*.34),1,e(0,0,31,'url(#light)',31,0)+e(0,3,6,'#fff5a6',9,1)))
const desk=r(-3,602,546,396,'url(#wood)',0,0)+rep(13,i=>r(i*46,625,43,346,'none',3,1.5).replace('<rect','<rect opacity=".29"'))+p('M-6 529H545V610H-6Z','#eac492',3)+rep(10,i=>p('M'+i*60+' 528l'+(i-4)*10+' 84','none',1).replace('<path','<path opacity=".24"'))+r(-6,608,552,19,'#a56840',2,3)+r(-9,607,556,5,'#ffd99a',2,0)+g(42,562,.86,jar('#db7243'))+g(78,559,1.14,jar(teal))+g(55,593,.78,bowl('#e9a027'))+g(38,938,1.5,rep(8,i=>g(0,0,1,p('M0 0 Q-30 -80 0 -137 Q22 -48 0 0','#466f4e',1.4),'',i*20-55))+r(-50,-24,100,86,'#bf7953'))+g(478,882,1.5,bowl('#c74a29')+rep(5,i=>e(i*20-40,-23-Math.sin(i*.8)*17,17,i%2?'#ac563b':'#d88c3a',17,1)))
const body=g(147,318,1.08,face(0,true))
const signBoard=g(368,170,1,r(-112,-30,224,60,paper,6,3)+t(0,10,30,'PICKUP',teal)+rep(2,i=>g(i?93:-93,-25,1,r(-12,-7,24,15,'#e3c897',0,0),'',i?14:-14)),'label')
const palm=(x,y,c)=>g(x,y,1,e(0,0,17,skin,20,3)+e(12,-7,8,skin,12,2),c)
const forearm=(cls,col)=>'<g class="'+cls+'"><path stroke="'+ink+'" stroke-width="40"/><path stroke="'+skin+'" stroke-width="34"/></g>'
const packet=g(196,489,1,e(0,60,66,'#aa805b',7,0)+bag,'parcel')
const client=g(421,323,1.05,face(1,true),'client')
const proof=g(335,433,.98,ticket+e(32,9,11,skin,16,2),'proof')
const world=defs+interior+topBar+body+client+desk+signBoard+forearm('rightArm')+forearm('claim')+forearm('reach')+packet+proof+palm(211,434,'seller')+palm(420,490,'buyer')
const captions=`0 Ek se do ke beech
1.68 Meena ki dukaan par
3 Bees log aaye
4.22 Khaana lekar gaye
5.6 Sirf baarah
6.6 Baaki aath kahaan gaye?
8.43 Meena ko laga
10.1 Thali mehngi hai?
12 Sau rupaye kaatkar
13.46 Nabbe likhne waali thi
15.29 Ek ladka bola
17 Didi, paise toh
18 Subah hi de diye
19.78 Ab khaana lene bhi
21 Isi line mein lagun?
22.8 Meena ne dekha
24.48 Aage waale bhaiya
25.93 Tay kar rahe the
27.25 Rajma ya kadhi?
29.25 Aur peechhe waale
30.55 Ghadi dekh rahe the
32.35 Bas, yahin thi
33.6 Chhoti si gadbad
35.23 Ek hi line
36.5 Do alag kaam
38.1 Koi khaana chun raha
39.66 Koi sirf apna
40.77 Dabba lene aaya
42.2 Agle din
43.12 Daam wahi rakhe
45.6 Bagal ki khidki kholi
47.54 Ek parchi chipka di
50.19 Order taiyaar hai?
52.27 Number dikhaiye
54 Dabba le jaiye
55.95 Usi ek ghante mein
57.56 Phir bees log aaye
59.01 Is baar athaarah
60.3 Khaana lekar gaye
61.96 Pehle aath laute
63.78 Ab sirf do
65.26 Ek din se faisla?
67.59 Jaldbaazi hoti
69.5 Poore hafte
71 Do cheezein gini
72.81 Kitne log aaye?
74.18 Kitne khaali haath laute?
76.35 Dukaan ka hisaab
77.91 Bill mein mil jaayega
79.52 Jo bina khareede gaye
81.8 Unhe kahaan ginte hain?`
const svg=document.querySelector('svg')
const tl=window.__timelines={main:gsap.timeline({paused:true})}
let T=tl.main
function add(html,start,end){
 svg.insertAdjacentHTML('beforeend','<g opacity="0">'+html+'</g>')
 let el=svg.lastChild
 T.set(el,{opacity:1},start).set(el,{opacity:0},end)
 return el
}
const el=add(world,45.6,55.95)
let q=c=>el.querySelector('.'+c)
const to=(c,s,d,v)=>T.to(q(c),{duration:d,ease:'sine.inOut',...v},s)
const at=(c,s,v)=>T.set(q(c),v,s)
to('blind',45.72,1.48,{scaleY:.01,transformOrigin:'50% 0%'})
to('seller',45.61,.16,{x:70,y:77})
to('seller',45.77,1.43,{x:55,y:-223})
to('seller',47.2,.39,{x:62,y:-90})
at('label',45.6,{opacity:0,x:-83,y:165,rotation:-9})
to('label',47.55,.24,{opacity:1})
to('label',47.6,.79,{x:0,y:0,rotation:0})
to('seller',47.6,.79,{x:81,y:-252})
to('seller',48.6,.85,{x:26,y:54})
to('seller',53.04,1.05,{x:135,y:54})
to('seller',54.24,.56,{x:4,y:17})
at('client',45.6,{x:242})
to('client',49.27,.9,{x:0})
at('proof',45.6,{x:240,y:47})
{const p=q('proof');T.set(p,{x:38,y:64,opacity:0},50.4);to('proof',50.4,.32,{opacity:1})};to('proof',50.4,.85,{x:-36,y:-41})
to('proof',52.85,.64,{x:-45,y:-19})
at('buyer',45.6,{x:197})
to('buyer',52.79,1.2,{x:-69})
to('parcel',53.04,1.05,{x:110})
for(let c of ['buyer','parcel','client','proof'])to(c,54.5,1.28,{x:'+=352'})
for(let [i,n]of [...el.querySelectorAll('.nod')].entries()){
 T.to(n,{rotation:i?9:-9,transformOrigin:'50% 90%',duration:.52,yoyo:true,repeat:1},i?53.2:47.5)
 T.to(n,{rotation:i?-6:9,transformOrigin:'50% 90%',duration:.47,yoyo:true,repeat:1},51.8)
}
for(let s of [47,50.3,53.5])T.to(el.querySelectorAll('.eyes'),{scaleY:.05,yoyo:true,duration:.08,repeat:1,transformOrigin:'50% 50%'},s)
window.pose=()=>{
 const pt=(c,x,y)=>[x+Number(gsap.getProperty(q(c),'x')),y+Number(gsap.getProperty(q(c),'y'))]
 function arm(c,a,b){
 let d='M'+a.join(' ')+' Q'+(a[0]*.68+b[0]*.32)+' '+(Math.max(a[1],b[1])+28)+' '+b.join(' ')
 for(let n of q(c).children)n.setAttribute('d',d)
 }
 arm('rightArm',[214,407],pt('seller',211,434))
 arm('claim',pt('client',358,438),pt('proof',365,443)); q('claim').style.opacity=gsap.getProperty(q('proof'),'opacity')
 arm('reach',pt('client',464,470),pt('buyer',420,490))
}
T.eventCallback('onUpdate',window.pose)
let caps=captions.split('\n').map(x=>x.split(' '))
caps.forEach(([s,...words],i)=>{
 let word=words.pop()
 let el=add(t(255,673,31,words.join(' ')+' <tspan fill="'+gold+'">'+word+'</tspan>','white',9),+s,+(caps[i+1]?.[0]||84))
 let a=el.firstChild
 if(a.getComputedTextLength()>404){a.setAttribute('textLength',404);a.setAttribute('lengthAdjust','spacingAndGlyphs')}
 T.from(a,{duration:.13,y:8},+s)
})
svg.insertAdjacentHTML('beforeend',r(44,88,188,26,ink,13,0)+t(138,106,13,'KALPANIK KAHANI',paper))
