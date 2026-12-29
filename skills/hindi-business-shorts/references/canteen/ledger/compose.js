const ink='#301d35', paper='#fff4d6', red='#e74737', teal='#008b87', gold='#ffc539',skin='#ee9f67'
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
head+=g(0,0,1,[-1,1].map(i=>e(27*i,5,16,'white',20,3)+e(27*i+(m?-4:4),6,8,ink,12,0)+e(27*i+1,2,3,'white',3,0)).join(''),'eyes')
head+=p(happy?'M-44 -19Q-30 -29 -14 -20 M14 -20Q29 -30 44 -19':'M-46 -16L-15 -24 M14 -21Q28 -31 44 -25','none',6)+p('M0 9l-6 13 9 2','none',3)+p(happy?'M-19 36Q0 41 19 35 Q0 63 -19 36Z':'M-13 46Q-4 35 12 41',happy?'white':'none',3)
if(m)head+=e(0,-19,5,red,5,1)+e(-69,32,9,gold)+e(69,32,9,gold)+e(13,21,4,gold,4,1)
if(b)head+=p('M0 28Q-19 19 -39 41Q-17 43 0 34 Q17 43 39 41Q19 19 0 28',ink)
return shirt+g(0,0,1,head,'nod')
}
const ticket=g(0,0,1,r(-34,-45,68,90,paper)+t(0,-20,10,'TOKEN')+p('M-28 -11H28','none',2)+t(0,27,34,'17'),' ',9)
const bag=p('M-25 -25Q-29 -105 0 -94Q28 -101 26 -25','none',8)+p('M-50 -52H50L59 53H-59Z','#efae60')+p('M31 -51L37 52H59L50 -51Z','#c16c40')+e(-8,1,28,paper)+t(-8,10,25,17)
const bowl=(f)=>e(0,37,80,'#a4533e',10,0)+p('M-78 -9Q-72 41 0 39Q72 41 78 -9Z',paper)+e(0,-9,78,'white',25)+e(0,-7,67,f,18,2)+rep(9,i=>e(i*12-48,-7+7*Math.sin(i*4),7,i%3?'#ffbc47':'#348456',4,1))
const clock=e(0,0,78,red)+e(0,0,68,paper)+rep(12,i=>g(0,0,1,r(-2,-62,4,10,ink,0,0),'',i*30))+p('M0 0L22 -36','none',8)+g(0,0,1,p('M0 0V-55','none',5),'hand')+e(0,0,6,gold)
const queue=g(140,433,1.3,face(2))+g(351,463,1.4,face(1))+g(530,492,1.3,face(3))
const shop=r(-100,-100,740,1300,'#ffca77')+rep(13,i=>r(-60,i*78,680,4,'#f7af62',0,0))+r(12,194,516,470,'#773345')+rep(3,i=>g(0,343+i*88,1,rep(9,j=>g(48+j*56,0,1,r(-20,-51,40,50,['#eb8055','#a5c484','#fed489'][j%3])+r(-22,-56,44,12,'#eeb86f')+r(-18,-34,36,18,paper,0,0)))+r(10,0,520,13,'#aa5741')))+r(0,226,540,400,ink,0,0).replace('<rect','<rect opacity=".23"')+rep(11,i=>r(-5+i*50,168,50,95,i%2?paper:red,23,3))+r(35,111,470,108,teal,20)+r(45,120,450,90,'none',14,2).replace('<rect','<rect stroke="#ffe7ac"')+t(270,173,37,'MEENA KI RASOI',paper)+t(270,199,16,'✦   GHAR JAISA KHAANA   ✦',gold)
const counter=r(-60,609,660,440,'#9d4040')+rep(11,i=>r(i*55,617,48,405,'#c5553a',2,2))+r(-80,576,700,52,'#ed9955')+r(-80,578,700,14,'#ffcf81',0,0)+r(42,771,456,128,'#773345',20)+rep(7,i=>g(90+i*60,834,1,p('M-18 0L0 -22L18 0L0 22Z',gold)))
const board=(str)=>r(-146,-96,292,192,'#bc6741',10)+r(-135,-84,270,168,'#16474b')+t(0,-35,22,'AAJ KI THALI',paper)+t(0,44,74,str,gold)
const arms=p('M-82 163 Q-97 99 -114 90 L-132 111Q-126 187 -82 163',skin)+ticket+e(-34,11,11,skin,18)
const shade=r(-100,-100,740,1250,ink,0,0).replace('<rect','<rect opacity=".65"')
const sign=(x,y,z,s,c=gold)=>g(x,y,1,r(-z/2,-26,z,52,c,12)+t(0,9,24,s),'pop')
const customer=g(314,365,1.62,face(1))+g(139,483,1.13,p('M69 98 Q5 99 -11 27 L15 17Q39 56 65 57Z',skin)+ticket+e(-32,14,10,skin,16),'lift',-10)
const menu=g(151,553,1.34,bowl('#9b3621'))+g(387,553,1.34,bowl('#f5b62b'))+sign(150,442,157,'Rajma')+sign(384,442,146,'Kadhi')
const owner=g(247,379,1.4,face(0))
const line=shop+owner+counter+g(0,0,1,g(68,521,1.34,face(2))+g(482,536,1.45,face(1)),'walk')
const desk=shop+shade+g(270,435,1,r(-214,-180,428,360,'#cf8659',18)+r(-201,-170,402,334,paper,16)+rep(8,i=>e(-168+i*48,-167,7,ink)+r(-171+i*48,-191,7,29,gold,3,2))+rep(5,i=>p('M-180 '+(-42+i*44)+'h360','none',1).replace('<path','<path opacity=".23"')),'',-3)
const scene=[
[0,line+sign(251,535,198,'20 log aaye')],
[4.22,shop+g(277,380,1.6,face(0))+counter+g(281,549,1.1,bowl('#a33825'))+sign(270,268,265,'12 ko khaana',paper)],
[6.6,line+sign(251,535,205,'8 log kahaan?',gold)],
[8.43,shop+g(290,375,1.57,face(0))+counter+g(115,305,.58,clock)],
[12,shop+shade+g(256,387,1.32,board('₹100'),'pop',-6)+sign(310,549,156,'₹90 ?')],
[15.29,shop+shade+customer+counter],
[19.78,shop+shade+customer+counter+sign(194,236,252,'Phir se line?',paper)],
[22.8,line],
[24.48,shop+shade+g(265,346,1.25,face(2))+counter+menu],
[29.25,shop+shade+g(151,415,1.52,face(3))+g(370,353,1.46,clock)+counter],
[32.35,shop+queue+counter+sign(265,282,211,'Ek hi line')],
[35.23,shop+shade+queue+counter+sign(158,287,174,'Order')+sign(378,318,178,'Pickup',paper)],
[38.1,shop+shade+g(265,346,1.25,face(2))+counter+menu],
[39.66,shop+shade+customer+counter+g(410,538,.82,bag,'pop')],
[42.2,shop+g(157,397,1.3,face(0,true))+counter+g(379,406,.85,board('₹100'),'pop',5)],
[45.6,shop+g(139,408,1.2,face(0,true))+r(257,256,16,325,'#e48858')+g(385,517,.99,bag)+g(263,258,1,r(0,0,264,323,teal)+rep(10,i=>p('M0 '+i*32+'h263','none',2)),'shutter')+counter+sign(387,337,185,'PICKUP')],
[50.19,shop+shade+g(151,418,1.52,ticket,'lift',-12)+g(379,414,1.49,bag,'pop',7)+sign(260,266,215,'PICKUP')],
[54,shop+g(337,373,1.5,face(1,true))+counter+g(165,518,1.49,p('M36 11Q73 25 87 1L95 40Q68 65 29 44',skin)+bag+e(49,19,13,skin,19),'lift')],
...[55.95,59.86,61.96].map((s,i)=>[s,desk+t(262,328,26,'1 PM   –   2 PM')+[121,206,302,403].map((x,j)=>t(x,373,15,['DIN','AAYE','LE GAYE','LAUTE'][j])+t(x,426,31,[1,20,12,8][j])+(i?g(x,483,1,t(0,0,31,[2,20,18,i==2?2:'?'][j],teal),'pop'):'')).join('')+(i==2?sign(267,555,258,'8 se sirf 2',gold):'')]),
[65.26,shop+owner+counter+g(404,320,.73,clock)],
[69.5,desk+t(263,328,28,'7 DIN KA HISAAB')+rep(7,i=>g(119+i*48,393,1,t(0,0,17,'MTWTFSS'[i])+p('M-12 35l10 10 17 -23','none',6).replace('<path','<path stroke="#008b87"'),'tick'))+sign(204,507,186,'Kitne aaye?')+sign(320,566,260,'Kitne laute?',paper)],
[76.35,shop+shade+g(265,421,1.1,r(-129,-150,258,300,paper)+t(0,-93,26,'BILL   #017')+p('M-107 -69H107 M-107 40H107','none',2)+t(0,-9,24,'Thali      ₹100')+t(0,92,37,'PAID',teal),'pop',-7)],
[79.52,shop+g(243,383,1.5,face(0,true))+counter+sign(268,543,315,'Aap ginte hain?')]
]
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
scene.forEach(([s,b],i)=>{
 const d=(scene[i+1]?.[0]||84)-s,el=add(g(0,0,1,b,'cam'),s,s+d)
 function go(c,opts,dur,delay=0){
 let a=el.querySelectorAll('.'+c)
 if(a.length)T.to(a,{duration:dur,ease:'sine.inOut',...opts},s+delay)
 }
 go('cam',{scale:1.055,transformOrigin:'50% 45%',ease:'none'},d)
 go('eyes',{scaleY:.05,yoyo:true,repeat:1,transformOrigin:'50% 50%'},.083,.61)
 go('nod',{rotation:i%2?6:-6,transformOrigin:'50% 90%',repeat:1,yoyo:true},d*.43)
 go('walk',{x:-48},d)
 go('lift',{y:-48,rotation:-9,transformOrigin:'50% 90%'},d*.55)
 go('hand',{rotation:137,svgOrigin:'0 0'},d)
 go('shutter',{scaleY:.04,transformOrigin:'50% 0%'},1.8)
 for(let c of ['pop','tick']){
 let a=el.querySelectorAll('.'+c)
 if(a.length)T.from(a,{duration:.35,opacity:0,scale:.6,ease:'back.out(1.5)',transformOrigin:'50% 50%',stagger:c=='tick'?.38:.16},s+(i==15?2:.08))
 }
})
let caps=captions.split('\n').map(x=>x.split(' '))
caps.forEach(([s,...words],i)=>{
 let word=words.pop()
 let el=add(t(258,657,36,words.join(' ')+' <tspan fill="'+gold+'">'+word+'</tspan>','white',9),+s,+(caps[i+1]?.[0]||84))
 let a=el.firstChild
 if(a.getComputedTextLength()>404){a.setAttribute('textLength',404);a.setAttribute('lengthAdjust','spacingAndGlyphs')}
 T.from(a,{duration:.13,y:8},+s)
})
svg.insertAdjacentHTML('beforeend',r(35,64,207,34,ink,17,0)+t(139,87,15,'KALPANIK KAHANI',paper))
