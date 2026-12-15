# make_sports_pages.py v2.0 · 2026-12-15（老師：課程放慢，程式拆成 3 節＋換角色 1 節＝4 節）；v1.5 · 2026-12-15（起跑說明改成：變數記的是下一步要跨的腳）；v1.4 · 2026-12-15（老師：拿掉起跑線角色，改教定位到 x y，x 一樣 y 不同）；v1.3 · 2026-12-15（第1節加起跑姿勢圖：右腳在前、左腳先跨）；v1.2 · 2026-12-14（第1節：遊戲地圖、變數盒子、改3個地方、計時器放進說出、每步試試看）；v1.1 · 2026-12-14（輪流按改用左腳、右腳圖解）；v1.0 · 2026-12-14
# 產生「大橋運動會 賽跑」四節教學頁：sports-day.html、sports-day-2.html、sports-day-3.html、sports-day-4.html（v2.0：程式分 3 節慢慢來，第 4 節換角色）
# 版面 CSS、角色分色、步驟導覽／投影模式、技能統整、完整程式分頁都沿用 space-defense.html（從那一頁擷取）。
# 用法：python3 tools/make_sports_pages.py（在 repo 根目錄執行）
import re, html
SRC = open('space-defense.html', encoding='utf8').read()
def cut(a, b, s=SRC, incl_b=False):
    i = s.index(a); j = s.index(b, i)
    return s[i:j + (len(b) if incl_b else 0)]
CSS = cut('<style>\n/* Layout', '<div class="wrap">')
SKILLTAB = cut('<div id="tabSkills" hidden>', '<footer>')
PBAR = cut('<div class="pbar" id="pbar" hidden>', '<script src="assets/scratch-blocks.js">')
COLORJS = cut('/* ---------- 角色標示', 'const TX=')
NAVJS = cut('/* ---------- 步驟導覽', '</script>')
TAIL = cut('<script src="assets/skills.js"></script>', '</body></html>', incl_b=True)
VER, DATE = 'v2.0', '2026-12-15'
CDN = 'https://cdn.assets.scratch.mit.edu/internalapi/asset/{}/get/'
JAIME = ['d6cc9814f7a6640e4c2b1a4276987dc5.png', '7fb579a98d6db257f1b16109d3c4609a.png', '5883bdefba451aaeac8d77c798d41eb0.png', '4b9d2162e30dbb924840575ed35fddb0.png', '63e56d28cc3e3d9b735e1f1d51248cc0.png']
AVERY = ['dc6a584704c09a3fbafb9825635a9fd4.svg', '448e54fb14b13d492885fc247e76b7f4.svg', '3a935fe75ac999e22b93d06b3081a271.svg', '8f439476a738251043d488d7a4bc6870.svg']
REF = '46dde2baba61a7e48463ae8e58441470.svg'
CREDIT = '原作：王聖閔老師「大橋運動會」賽跑遊戲（Cona 老師 114 運動會版），改寫成四年級版'
TITLES = {1: '男生跑起來', 2: '終點計時＋女生加入', 3: '裁判發令', 4: '換成大橋運動會角色'}
FILES = {1: 'sports-day.html', 2: 'sports-day-2.html', 3: 'sports-day-3.html', 4: 'sports-day-4.html'}

# ---------- 每段程式（積木資料，給 assets/scratch-blocks.js 的 renderScript） ----------
BLOCKJS = r"""
const HAT={t:'hat',c:'event',p:['當',{flag:1},'被點擊']};
const KEYHAT=k=>({t:'hat',c:'event',p:['當',{dd:k},'鍵被按下']});
const RECV=n=>({t:'hat',c:'event',p:['當收到訊息',{dd:n}]});
const BCAST=n=>({t:'s',c:'event',p:['廣播訊息',{dd:n}]});
const T=v=>({rep:{c:'data',p:[v]}});
const EQ=(v,x)=>({bool:{c:'operators',p:[T(v),'=',{n:x}]}});
const IF=(cond,inn)=>({t:'c',c:'control',p:['如果',cond,'那麼'],in:inn});
const TOUCH=n=>({bool:{c:'sensing',p:['碰到',{dd:n},'？']}});
const WAITU=c=>({t:'s',c:'control',p:['等待直到',c]});
const GOTO=n=>({t:'s',c:'motion',p:['定位到',{dd:n},'位置']});
const GOTOXY=(x,y)=>({t:'s',c:'motion',p:['定位到 x:',{n:String(x)},'y:',{n:String(y)}]});
const MOVE=n=>({t:'s',c:'motion',p:['移動',{n:String(n)},'點']});
const NEXT={t:'s',c:'looks',p:['造型換成下一個']};
const SETV=(v,x)=>({t:'s',c:'data',p:['變數',{dd:v},'設為',{n:x}]});
const RESET={t:'s',c:'sensing',p:['計時器重置']};
const SAY=(m,s)=>({t:'s',c:'looks',p:['說出',{n:m},'持續',{n:String(s)},'秒']});
const SAYT={t:'s',c:'looks',p:['說出',{rep:{c:'sensing',p:['計時器']}},'持續',{n:'3'},'秒']};
const SOUND=n=>({t:'s',c:'sound',p:['播放音效',{dd:n}]});
const STOP={t:'s',c:'control',cap:1,p:['停止',{dd:'全部'}]};
const run1=(v,a,start)=>[HAT,GOTOXY(...start),SETV(v,a.toUpperCase()),RESET,SAY('輪流按 '+a+'、'+(a==='Z'?'X':'2')+'，跑到終點！',2)];
const keyS=(v,a,b)=>[KEYHAT(a.toLowerCase()),IF(EQ(v,a),[MOVE(10),NEXT,SETV(v,b)])];
const run2=(v,a,b,start)=>[HAT,GOTOXY(...start),SETV(v,'不能跑'),SAY('輪流按 '+a+'、'+b+'，跑到終點！',2)];
const go2=(v,a)=>[RECV('開始'),SETV(v,a),WAITU(TOUCH('終點')),BCAST('比賽結束'),SAY('我贏了！',3)];
const SCRIPTS={
  b1:run1('男生要按','Z',[-202,22]), bz:keyS('男生要按','Z','X'), bx:keyS('男生要按','X','Z'),
  b4:[HAT,WAITU(TOUCH('終點')),SAYT,STOP],
  b1n:run2('男生要按','Z','X',[-202,22]), b4n:go2('男生要按','Z'), b5:[RECV('比賽結束'),SETV('男生要按','不能跑')],
  g1:run2('女生要按','1','2',[-202,-80]), g1k:keyS('女生要按','1','2'), g2k:keyS('女生要按','2','1'), g4:go2('女生要按','1'), g5:[RECV('比賽結束'),SETV('女生要按','不能跑')],
  r1:[HAT,SOUND('各就位'),SAY('各就位',2),SOUND('預備'),SAY('預備',2),SOUND('起跑槍聲'),SAY('GO！',0.5),RESET,BCAST('開始')],
  r2:[RECV('比賽結束'),SAYT,STOP],
  b1a:[HAT,GOTOXY(-202,22),SETV('男生要按','Z'),SAY('輪流按 Z、X，跑到終點！',2)],
  g1a:run1('女生要按','1',[-202,-80]), g4a:[HAT,WAITU(TOUCH('終點')),SAYT,STOP],
  ch1:[MOVE(15)], ch2:[SAY('大橋加油！',3)]
};
document.querySelectorAll('[data-script]').forEach(el=>{el.innerHTML=renderScript(SCRIPTS[el.dataset.script]);});
"""

def fig_turn():
    return r"""
FIGS.turn=()=>{
  // 腳印：L＝左腳（藍，按 z）、R＝右腳（橘，按 x）
  const FOOT=(x,y,side,sc=1,op=1,rot=0)=>{const c=side==='L'?'#4C97FF':'#FF8C1A',m=side==='L'?-1:1;
    return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${m*sc} ${sc})" opacity="${op}"><ellipse cx="0" cy="8" rx="13" ry="22" fill="${c}"/><ellipse cx="2" cy="34" rx="9" ry="10" fill="${c}"/>`+
      [[-9,-19,4.2],[-2,-22,4.6],[5,-21,4.2],[10,-17,3.6],[13,-11,3.2]].map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}" fill="${c}"/>`).join('')+`</g>`;};
  const KEY=(x,y,k,c)=>`<rect x="${x}" y="${y}" width="34" height="34" rx="6" fill="#fff" stroke="${c}" stroke-width="3"/>`+TX(x+17,y+24,k,`text-anchor="middle" font-size="18" font-weight="700" fill="${c}"`);
  const PILL=(x,y,v)=>`<rect x="${x-46}" y="${y}" width="92" height="22" rx="11" fill="#FF8C1A"/>`+TX(x,y+16,'男生要按 '+v,'text-anchor="middle" font-size="12" font-weight="700" fill="#fff"');
  let s=`<svg viewBox="0 0 660 500" role="img" aria-label="跑步要左腳右腳輪流：z 是左腳、x 是右腳"><rect width="660" height="500" rx="10" fill="#fff"/>`+ARW('ta','#9AA5B5');
  s+=TX(330,30,'跑步要「左腳、右腳」輪流踏','text-anchor="middle" font-size="20" font-weight="700" fill="#2A231E"');
  // 按鍵對照
  s+=FOOT(170,70,'L',.75)+KEY(196,58,'Z','#4C97FF')+TX(240,82,'左腳','font-size="16" font-weight="700" fill="#4C97FF"');
  s+=FOOT(400,70,'R',.75)+KEY(426,58,'X','#FF8C1A')+TX(470,82,'右腳','font-size="16" font-weight="700" fill="#FF8C1A"');
  // 正確：跑道上的腳印
  s+=`<rect x="20" y="112" width="620" height="196" rx="12" fill="#E8F5EC"/>`+TX(36,136,'✅ 輪流踏：左、右、左、右 → 一直往前跑','font-size="15" font-weight="700" fill="#2C7A4B"');
  s+=`<rect x="40" y="148" width="580" height="104" rx="6" fill="#C96B4B"/><path d="M40 200H620" stroke="#fff" stroke-width="2" stroke-dasharray="10 8" opacity=".7"/>`;
  const seq=[['L','z','X'],['R','x','Z'],['L','z','X'],['R','x','Z']];
  seq.forEach(([f,k,next],i)=>{const x=105+i*125,y=f==='L'?172:208;s+=FOOT(x,y,f,.8,1,90);
    s+=TX(x,272,'按 '+k+(f==='L'?'（左腳）':'（右腳）'),`text-anchor="middle" font-size="14" font-weight="700" fill="${f==='L'?'#4C97FF':'#FF8C1A'}"`)+PILL(x,278,next);});
  s+=`<path d="M590 200h22" stroke="#fff" stroke-width="3" marker-end="url(#ta)"/>`+TX(600,186,'🏁','text-anchor="middle" font-size="18"');
  // 錯誤：同一隻腳踏兩次
  s+=`<rect x="20" y="322" width="620" height="160" rx="12" fill="#FDECEA"/>`+TX(36,346,'❌ 一直按 z ＝ 左腳踏了又踏？跑不動！','font-size="15" font-weight="700" fill="#B3261E"');
  s+=FOOT(90,401,'L',.7,1,90)+FOOT(150,401,'L',.7,.45,90);
  s+=`<path d="M132 378l36 46M168 378l-36 46" stroke="#E5323E" stroke-width="5" stroke-linecap="round"/>`;
  s+=TX(90,446,'按 z','text-anchor="middle" font-size="13" font-weight="700" fill="#4C97FF"')+TX(150,446,'又按 z','text-anchor="middle" font-size="13" font-weight="700" fill="#4C97FF"');
  s+=TX(210,382,'踏完左腳，變數已經變成','font-size="14" fill="#2A231E"')+PILL(420,367,'X');
  s+=TX(210,410,'「如果 男生要按 ＝ Z」不成立 → 不會動','font-size="14" font-weight="700" fill="#B3261E"');
  s+=TX(210,436,'按著不放也一樣：一定要換右腳（按 x）才會再往前。','font-size="13" fill="#6B5F55"');
  s+=TX(210,460,'變數「男生要按」就是在記：下一步該哪一隻腳。','font-size="13" fill="#6B5F55"');
  return s+'</svg>';};
"""

def fig_l1():
    return r"""
FIGS.map1=()=>{let s=`<svg viewBox="0 0 660 300" role="img" aria-label="遊戲怎麼玩"><rect width="660" height="300" rx="10" fill="#fff"/>`+ARW('ma','#B4532A');
  s+=`<rect x="30" y="60" width="600" height="120" rx="8" fill="#C96B4B"/><path d="M30 120H630" stroke="#fff" stroke-width="2" stroke-dasharray="12 8" opacity=".6"/>`;
  s+=TX(90,198,'起跑：x -202、y 22','text-anchor="middle" font-size="13" fill="#575E75"');
  s+=`<rect x="574" y="62" width="8" height="116" fill="#111"/>`+TX(578,198,'終點（黑線）','text-anchor="middle" font-size="13" fill="#575E75"');
  s+=`<image href="${WHO.b[2]}" x="62" y="70" width="56" height="90"/>`;
  s+=`<path d="M130 120H560" stroke="#FFE08A" stroke-width="4" marker-end="url(#ma)"/>`;
  const C=(n,x,y,t,c)=>`<circle cx="${x}" cy="${y}" r="14" fill="${c}"/>`+TX(x,y+5,n,'text-anchor="middle" font-size="15" font-weight="700" fill="#fff"')+TX(x+20,y+5,t,'font-size="14" font-weight="700" fill="#2A231E"');
  s+=C('①',60,30,LN===1?'綠旗：回到起跑位置':'綠旗：回到起跑位置、計時器歸零','#B4532A');
  s+=C('②',250,230,'按 z（左腳）往前一步','#4C97FF');
  s+=C('③',250,262,'按 x（右腳）往前一步','#FF8C1A');
  s+=LN===1?C('④',440,30,'碰到終點說秒數（下一節）','#B9B2A8'):C('④',440,30,'碰到終點：說出跑了幾秒','#B4532A');
  s+=TX(30,290,LN===1?'這一節先寫 ①②③，全部在「男生」身上':'4 段程式全部寫在「男生」身上','font-size="13" fill="#6B5F55"');
  return s+'</svg>';};
FIGS.stance=()=>{let s=`<svg viewBox="0 0 660 330" role="img" aria-label="起跑姿勢：右腳在前、左腳在後，槍響後左腳先跨出"><rect width="660" height="330" rx="10" fill="#fff"/>`+ARW('sa','#4C97FF');
  s+=TX(330,28,'起跑姿勢：右腳在前、左腳在後，「砰！」左腳先跨出去','text-anchor="middle" font-size="17" font-weight="700" fill="#2A231E"');
  // 左半：側面小人（面向右）
  s+=`<rect x="20" y="44" width="330" height="270" rx="12" fill="#F4F6FB"/>`+TX(36,68,'側面看','font-size="13" font-weight="700" fill="#6B5F55"');
  s+=`<path d="M30 262H340" stroke="#9AA5B5" stroke-width="3"/><rect x="262" y="254" width="8" height="16" fill="#fff" stroke="#C0392B" stroke-width="1.5"/>`+TX(278,252,'起跑線','font-size="12" fill="#C0392B"');
  // 身體前傾
  s+=`<circle cx="232" cy="112" r="16" fill="#FFD9B3" stroke="#2A231E" stroke-width="3"/>`;
  s+=`<path d="M222 128L190 190" stroke="#2A231E" stroke-width="7" stroke-linecap="round"/>`;
  s+=`<path d="M214 145L250 160M214 145L176 150" stroke="#2A231E" stroke-width="5" stroke-linecap="round"/>`;
  // 右腳（前，橘）、左腳（後，藍）
  s+=`<path d="M190 190L232 214L244 258" stroke="#FF8C1A" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M236 260h22" stroke="#FF8C1A" stroke-width="8" stroke-linecap="round"/>`;
  s+=`<path d="M190 190L150 222L110 250" stroke="#4C97FF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M104 254h20" stroke="#4C97FF" stroke-width="8" stroke-linecap="round"/>`;
  s+=TX(246,290,'右腳在前','text-anchor="middle" font-size="15" font-weight="700" fill="#FF8C1A"')+TX(114,290,'左腳在後','text-anchor="middle" font-size="15" font-weight="700" fill="#4C97FF"');
  s+=`<path d="M100 244C90 60 320 50 318 240" fill="none" stroke="#4C97FF" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#sa)"/>`+TX(110,96,'砰！左腳先跨','font-size="15" font-weight="700" fill="#4C97FF"');
  // 右半：腳印＋按鍵
  const FT=(x,y,c,m,op=1)=>`<g transform="translate(${x} ${y}) rotate(90) scale(${m*.75} .75)" opacity="${op}"><ellipse cx="0" cy="8" rx="13" ry="22" fill="${c}"/><ellipse cx="2" cy="34" rx="9" ry="10" fill="${c}"/>`+[[-9,-19,4.2],[-2,-22,4.6],[5,-21,4.2],[10,-17,3.6],[13,-11,3.2]].map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}" fill="${c}"/>`).join('')+`</g>`;
  s+=`<rect x="366" y="44" width="274" height="270" rx="12" fill="#F4F6FB"/>`+TX(382,68,'從上面看（往右跑）','font-size="13" font-weight="700" fill="#6B5F55"');
  s+=`<path d="M590 84V200" stroke="#fff" stroke-width="6"/><path d="M590 84V200" stroke="#C0392B" stroke-width="1.5" stroke-dasharray="4 3"/>`;
  s+=FT(540,165,'#FF8C1A',1)+TX(540,200,'右腳（前）','text-anchor="middle" font-size="12" font-weight="700" fill="#FF8C1A"');
  s+=FT(430,115,'#4C97FF',-1)+TX(430,150,'左腳（後）','text-anchor="middle" font-size="12" font-weight="700" fill="#4C97FF"');
  s+=FT(610,115,'#4C97FF',-1,.35)+`<path d="M462 112C500 86 560 86 592 108" fill="none" stroke="#4C97FF" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#sa)"/>`+TX(530,82,'第一步','text-anchor="middle" font-size="13" font-weight="700" fill="#4C97FF"');
  s+=`<rect x="382" y="222" width="242" height="78" rx="10" fill="#fff" stroke="#FF8C1A" stroke-width="2"/>`;
  s+=TX(503,244,'變數記的是「下一步要跨的腳」','text-anchor="middle" font-size="14" font-weight="700" fill="#C2660C"');
  s+=TX(503,266,'右腳已經在前面了，下一步跨左腳','text-anchor="middle" font-size="13" fill="#2A231E"')+TX(503,286,'→ 所以設 Z','text-anchor="middle" font-size="14" font-weight="700" fill="#4C97FF"');
  
  return s+'</svg>';};
FIGS.xy=()=>{let s=`<svg viewBox="0 0 660 330" role="img" aria-label="座標：x 一樣是 -202，男生 y 22、女生 y -80"><rect width="660" height="330" rx="10" fill="#fff"/>`+ARW('xa','#6B5F55');
  const X=v=>90+(v+240)*1.0,Y=v=>165-v*0.8;
  s+=`<rect x="90" y="21" width="480" height="288" rx="6" fill="#C96B4B" opacity=".9"/>`;
  [60,-20,-100].forEach(v=>s+=`<path d="M90 ${Y(v)}H570" stroke="#fff" stroke-width="2" opacity=".6"/>`);
  s+=`<path d="M90 ${Y(0)}H586" stroke="#fff" stroke-width="2" marker-end="url(#xa)"/>`+TX(596,Y(0)+5,'x','font-size="16" font-weight="700" fill="#2A231E"');
  s+=`<path d="M${X(0)} 312V14" stroke="#fff" stroke-width="2" marker-end="url(#xa)"/>`+TX(X(0)+10,16,'y','font-size="16" font-weight="700" fill="#2A231E"');
  s+=TX(X(-240)+4,Y(0)-6,'-240','font-size="11" fill="#fff"')+TX(X(240)-26,Y(0)-6,'240','font-size="11" fill="#fff"');
  s+=`<path d="M${X(-202)} 24V306" stroke="#FFE08A" stroke-width="3" stroke-dasharray="8 6"/>`+TX(X(-202)+8,300,'x 都是 -202（同一條起跑線）','font-size="13" font-weight="700" fill="#FFE08A"');
  const P=(y,c,t,sub)=>`<circle cx="${X(-202)}" cy="${Y(y)}" r="9" fill="${c}" stroke="#fff" stroke-width="3"/>`+`<rect x="${X(-202)+18}" y="${Y(y)-18}" width="210" height="36" rx="8" fill="#fff"/>`+TX(X(-202)+28,Y(y)+5,t,`font-size="15" font-weight="700" fill="${c}"`)+TX(X(-202)+152,Y(y)+5,sub,'font-size="12" fill="#6B5F55"');
  s+=P(22,'#B4532A','男生 x -202，y 22','（第1節）')+P(-80,'#C2416F','女生 x -202，y -80','（第2節）');
  s+=`<rect x="${X(199)-4}" y="30" width="8" height="250" fill="#111"/>`+TX(X(199)-8,46,'終點','text-anchor="end" font-size="13" font-weight="700" fill="#fff"');
  s+=TX(20,Y(22)+5,'y 22','font-size="13" font-weight="700" fill="#B4532A"')+TX(16,Y(-80)+5,'y -80','font-size="13" font-weight="700" fill="#C2416F"');
  return s+'</svg>';};
FIGS.var1=()=>{let s=`<svg viewBox="0 0 640 170" role="img" aria-label="變數男生要按像一個盒子"><rect width="640" height="170" rx="10" fill="#fff"/>`;
  s+=`<rect x="24" y="30" width="190" height="110" rx="12" fill="#FFF3E6" stroke="#FF8C1A" stroke-width="3"/>`+TX(119,58,'變數：男生要按','text-anchor="middle" font-size="16" font-weight="700" fill="#C2660C"');
  s+=`<rect x="84" y="72" width="70" height="46" rx="8" fill="#FF8C1A"/>`+TX(119,104,'Z','text-anchor="middle" font-size="28" font-weight="700" fill="#fff"');
  s+=TX(236,62,'像一個貼了名字的盒子，裡面放一個字：','font-size="15" fill="#2A231E"');
  s+=TX(250,94,'Z ＝ 輪到左腳（按 z 才會走）','font-size="15" font-weight="700" fill="#4C97FF"');
  s+=TX(250,124,'X ＝ 輪到右腳（按 x 才會走）','font-size="15" font-weight="700" fill="#FF8C1A"');
  s+=TX(236,154,'綠旗一按就放 Z：第一步先踏左腳。','font-size="13" fill="#6B5F55"');
  return s+'</svg>';};
FIGS.diff=()=>{let s=`<svg viewBox="0 0 640 250" role="img" aria-label="按x的程式要改三個地方"><rect width="640" height="250" rx="10" fill="#fff"/>`+ARW('da','#E5323E');
  s+=TX(170,30,'② 按 z（左腳）','text-anchor="middle" font-size="16" font-weight="700" fill="#4C97FF"')+TX(470,30,'③ 按 x（右腳）','text-anchor="middle" font-size="16" font-weight="700" fill="#FF8C1A"');
  const row=(i,label,a,b)=>{const y=52+i*64;
    return `<rect x="20" y="${y}" width="600" height="52" rx="10" fill="${i%2?'#FAFAFA':'#F4F6FB'}"/>`+`<circle cx="44" cy="${y+26}" r="14" fill="#E5323E"/>`+TX(44,y+31,String(i+1),'text-anchor="middle" font-size="14" font-weight="700" fill="#fff"')+
      TX(66,y+31,label,'font-size="13" fill="#6B5F55"')+`<rect x="140" y="${y+10}" width="150" height="32" rx="16" fill="#FFBF00"/>`+TX(215,y+32,a,'text-anchor="middle" font-size="15" font-weight="700" fill="#fff"')+
      `<path d="M300 ${y+26}H420" stroke="#E5323E" stroke-width="3" marker-end="url(#da)"/>`+TX(360,y+20,'改成','text-anchor="middle" font-size="12" font-weight="700" fill="#E5323E"')+
      `<rect x="430" y="${y+10}" width="170" height="32" rx="16" fill="#FFF" stroke="#E5323E" stroke-width="3"/>`+TX(515,y+32,b,'text-anchor="middle" font-size="15" font-weight="700" fill="#E5323E"');};
  s+=row(0,'哪個鍵','當 z 鍵被按下','當 x 鍵被按下')+row(1,'輪到誰','男生要按 = Z','男生要按 = X')+row(2,'下一步','設為 X','設為 Z');
  return s+'</svg>';};
FIGS.timer=()=>{let s=`<svg viewBox="0 0 640 200" role="img" aria-label="把計時器放進說出的格子"><rect width="640" height="200" rx="10" fill="#fff"/>`+ARW('tma','#5CB1D6');
  s+=`<rect x="30" y="110" width="330" height="48" rx="8" fill="#9966FF"/>`+TX(50,141,'說出','font-size="16" font-weight="700" fill="#fff"');
  s+=`<rect x="98" y="120" width="120" height="28" rx="14" fill="#fff" stroke="#E5323E" stroke-width="3" stroke-dasharray="5 4"/>`+TX(228,141,'持續 3 秒','font-size="16" font-weight="700" fill="#fff"');
  s+=`<rect x="420" y="40" width="110" height="34" rx="17" fill="#5CB1D6"/>`+TX(475,63,'計時器','text-anchor="middle" font-size="16" font-weight="700" fill="#fff"');
  s+=TX(475,28,'偵測類的橢圓形積木','text-anchor="middle" font-size="12" fill="#6B5F55"');
  s+=`<path d="M440 76C380 100 260 92 172 118" fill="none" stroke="#5CB1D6" stroke-width="4" marker-end="url(#tma)"/>`+TX(330,92,'拖進白色格子','text-anchor="middle" font-size="14" font-weight="700" fill="#2B8EB8"');
  s+=TX(30,186,'放好後，男生會說出跑了幾秒，例如「8.53」。','font-size="13" fill="#6B5F55"');
  return s+'</svg>';};
"""

def fig_bcast():
    return r"""
FIGS.bcast=()=>{let s=`<svg viewBox="0 0 640 220" role="img" aria-label="裁判廣播開始"><rect width="640" height="220" rx="10" fill="#fff"/>`+ARW('ba','#C88330');
  s+=`<image href="${WHO.rf[2]}" x="18" y="40" width="80" height="110"/>`+TX(58,170,'裁判','text-anchor="middle" font-size="13" fill="#575E75"');
  s+=`<rect x="110" y="72" width="140" height="40" rx="8" fill="#FFBF00"/>`+TX(180,98,'廣播訊息 開始','text-anchor="middle" font-size="14" font-weight="700" fill="#fff"');
  s+=`<path d="M255 92H350" stroke="#C88330" stroke-width="3" stroke-dasharray="7 5" marker-end="url(#ba)"/>`+TX(302,82,'📢 預備…砰！','text-anchor="middle" font-size="12" font-weight="700" fill="#C88330"');
  [['男生',40,'#B4532A'],['女生',125,'#C2416F']].forEach(([n,y,c])=>{s+=`<rect x="360" y="${y}" width="250" height="52" rx="26" fill="#FFBF00"/>`+TX(485,y+22,'當收到訊息 開始','text-anchor="middle" font-size="14" font-weight="700" fill="#fff"')+TX(485,y+42,n+'：變成可以跑','text-anchor="middle" font-size="12" fill="#fff"');});
  return s+'</svg>';};
"""

def sim(lesson):
    q = lesson == 4
    boy_imgs = "['files/sports/boy_q.svg']" if q else '[' + ','.join(f"'{CDN.format(m)}'" for m in JAIME) + ']'
    girl_imgs = "['files/sports/girl_q.svg']" if q else '[' + ','.join(f"'{CDN.format(m)}'" for m in AVERY) + ']'
    ref_img = "'files/sports/mascot.png'" if q else f"'{CDN.format(REF)}'"
    # 預覽尺寸：寬度（舞台單位）
    return r"""
(function(){
  const $=id=>document.getElementById(id);const LESSON=%d;
  const stage=$('stage'),inner=$('inner'),status=$('status');
  let scale=1;function fit(){scale=stage.clientWidth/480;inner.style.transform=`scale(${scale})`;}new ResizeObserver(fit).observe(stage);fit();
  const R=(id,imgs,res,size,x,y,key1,key2,label)=>({el:$(id),imgs,res,size,x,y,x0:x,c:0,k1:key1,k2:key2,v:'不能跑',label,bub:$(id+'B'),say:0});
  const boy=R('boy',%s,%s,%s,-202,22,'Z','X','男生'),girl=LESSON>=2?R('girl',%s,%s,%s,-202,-80,'1','2','女生'):null,ref=LESSON>=3?{el:$('ref'),bub:$('refB'),say:0,x:163,y:-140,size:%s,img:%s}:null;
  const runners=[boy,girl].filter(Boolean);
  function place(r){const im=r.el;if(!im.naturalWidth)return;const w=im.naturalWidth/r.res*r.size/100,h=im.naturalHeight/r.res*r.size/100;r.w=w;r.h=h;
    im.style.width=w+'px';im.style.height=h+'px';im.style.left=(r.x+240-w/2)+'px';im.style.top=(180-r.y-h/2)+'px';
    if(r.bub){const bw=r.bub.offsetWidth||60;r.bub.style.left=Math.min(r.x+240-8,474-bw)+'px';r.bub.style.top=(180-r.y-h/2-40)+'px';r.bub.hidden=!r.say;}}
  function draw(){runners.forEach(place);if(ref)place(ref);
    $('vBoy').textContent=boy.v;if(girl)$('vGirl').textContent=girl.v;if($('timeV'))$('timeV').textContent=(t0?((performance.now()-t0)/1000):0).toFixed(1);}
  runners.forEach(r=>{r.el.addEventListener('load',()=>place(r));r.el.src=r.imgs[0];});if(ref){ref.res=ref.img.endsWith('.png')?2:1;ref.el.addEventListener('load',draw,{once:true});ref.el.src=ref.img;}
  let running=false,t0=0,timers=[],tm=null,ended=false;
  const later=(ms,fn)=>timers.push(setTimeout(fn,ms));
  function say(o,msg,ms){o.bub.textContent=msg;o.say=1;draw();if(ms)later(ms,()=>{o.say=0;draw();});}
  function stopAll(why){running=false;timers.forEach(clearTimeout);timers=[];clearInterval(tm);tm=null;status.innerHTML=`狀態：<b>停止全部</b>（${why}）`;}
  function step(r,key){if(!running)return;const k=key.toUpperCase();if(k!==r.k1&&k!==r.k2)return;
    const demo=$('demoIf')&&$('demoIf').checked;
    if(!demo&&r.v!==k)return;
    r.x+=10;r.c=(r.c+1)%%r.imgs.length;r.el.src=r.imgs[r.c];if(!demo)r.v=(k===r.k1?r.k2:r.k1);draw();check(r);}
  function check(r){if(ended)return;if(LESSON===1){if(r.x>225){r.x=225;draw();}return;}if(r.x+ (r.w||40)/2 < 196)return;ended=true;
    if(LESSON===2){const sec=((performance.now()-t0)/1000).toFixed(2);t0=0;say(r,sec,3000);draw();$('timeV').textContent=sec;later(3000,()=>stopAll(r.label+' 碰到終點，說出計時器'));return;}
    const sec=((performance.now()-t0)/1000).toFixed(2);t0=0;
    if(!$('demoEnd')||!$('demoEnd').checked)runners.forEach(x=>x.v='不能跑');
    say(r,'我贏了！',3000);say(ref,sec,3000);draw();$('timeV').textContent=sec;later(3000,()=>stopAll(r.label+' 先碰到終點，廣播「比賽結束」'));}
  function start(){stopAll('');running=true;ended=false;
    runners.forEach(r=>{r.x=r.x0;r.c=0;r.el.src=r.imgs[0];r.say=0;});
    if(LESSON<=2){runners.forEach(r=>{r.v=r.k1;say(r,'輪流按 '+r.k1+'、'+r.k2+'，跑到終點！',2000);});t0=LESSON===2?performance.now():0;status.innerHTML='狀態：<b>執行中</b>　'+(LESSON===1?'輪流按 Z、X':'男生輪流按 Z、X，女生輪流按 1、2')+'（手機按下面的按鈕）';}
    else{const cheat=$('demoFalse')&&$('demoFalse').checked;runners.forEach(r=>{r.v=cheat?r.k1:'不能跑';say(r,'輪流按 '+r.k1+'、'+r.k2+'，跑到終點！',2000);});t0=0;
      status.innerHTML='狀態：<b>執行中</b>　等裁判喊「GO！」';
      say(ref,'各就位',2000);later(2000,()=>say(ref,'預備',2000));later(4000,()=>say(ref,'GO！',500));
      later(4500,()=>{t0=performance.now();runners.forEach(r=>{if(!ended)r.v=r.k1;});status.innerHTML='狀態：<b>執行中</b>　廣播「開始」：男生輪流按 Z、X，女生輪流按 1、2';draw();});}
    tm=setInterval(draw,100);draw();}
  const act=(el,fn)=>{el.addEventListener('click',fn);el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();fn();}});};
  act($('flagBtn'),start);act($('stopBtn'),()=>{if(running)stopAll('按了紅色停止');});
  window.addEventListener('keydown',e=>{if(!running||document.body.classList.contains('present'))return;const k=e.key.toUpperCase();
    if(e.repeat&&!($('demoIf')&&$('demoIf').checked))return;
    runners.forEach(r=>{if(k===r.k1||k===r.k2){e.preventDefault();step(r,k);}});});
  document.querySelectorAll('.keys [data-k]').forEach(b=>b.addEventListener('pointerdown',e=>{e.preventDefault();const k=b.dataset.k;runners.forEach(r=>{if(k===r.k1||k===r.k2)step(r,k);});}));
  draw();
})();
""" % (lesson, boy_imgs, 1 if q else 2, 40 if q else 45, girl_imgs, 1, 40 if q else 45, 80 if q else 65, ref_img)

def page(lesson):
    q = lesson == 4
    BD = 'files/sports/bd_track.png'
    who_imgs = {
        'b': 'files/sports/boy_q.svg' if q else CDN.format(JAIME[0]),
        'g': 'files/sports/girl_q.svg' if q else CDN.format(AVERY[0]),
        'rf': 'files/sports/mascot.png' if q else CDN.format(REF),
    }
    series = ''.join(f'<a href="{FILES[i]}" class="{"on" if i == lesson else ""}">第{i}節 {TITLES[i]}</a>' for i in (1, 2, 3, 4)) + '<a href="ilc-upload.html" class="ilcpill">⬆ 上傳宜蘭 Scratch</a>'
    keysbtn = '<button class="btn" type="button" data-k="Z">Z</button><button class="btn" type="button" data-k="X">X</button>' + ('<button class="btn solid" type="button" data-k="1">1</button><button class="btn solid" type="button" data-k="2">2</button>' if lesson >= 2 else '')
    mons = '<div class="mon">男生要按 <b id="vBoy">不能跑</b></div>' + ('<div class="mon" style="top:30px">女生要按 <b id="vGirl">不能跑</b></div>' if lesson >= 2 else '') + (f'<div class="mon" style="top:{55 if lesson>=2 else 30}px">計時器 <b id="timeV">0.0</b></div>' if lesson >= 2 else '')
    sprites = '<img class="sp" id="boy" alt="男生"><div class="bub" id="boyB" hidden></div>'
    if lesson >= 2:
        sprites = '<img class="sp" id="girl" alt="女生"><div class="bub" id="girlB" hidden></div>' + sprites + ('<img class="sp" id="ref" alt="裁判"><div class="bub" id="refB" hidden></div>' if lesson >= 3 else '')
    demo = {1: '<label for="demoIf">示範</label><span><input id="demoIf" type="checkbox"> 拿掉 <b>如果 男生要按 = Z</b>，按住同一個鍵不放看看（作弊！）</span>',
            2: '<label for="demoIf">示範</label><span><input id="demoIf" type="checkbox"> 拿掉 <b>如果 女生要按 = 1</b>，按住同一個鍵不放看看（作弊！）</span>',
            4: '<label for="demoIf">示範</label><span><input id="demoIf" type="checkbox"> 拿掉 <b>如果 男生要按 = Z</b>，按住同一個鍵不放看看</span>',
            3: '<label for="demoFalse">示範</label><span><input id="demoFalse" type="checkbox"> 拿掉綠旗時的 <b>男生要按 設為 不能跑</b>，裁判還沒喊 GO 就按按看（偷跑！）</span>',
}[lesson]
    body = LESSON_BODY[lesson]
    goals, timeline, steps, summary = body['goals'], body['timeline'], body['steps'], body['summary']
    who = f"""const WHO={{b:['男生','#B4532A','{who_imgs['b']}'],g:['女生','#C2416F','{who_imgs['g']}'],rf:['{'裁判（吉祥物）' if q else '裁判'}','#1F6F9C','{who_imgs['rf']}'],
fin:['終點','#3B4252','files/sports/finish.svg'],st:['舞台','#1F6F5C','{BD}']}};
const IMG={{bd:'{BD}'}};"""
    colorjs = COLORJS.replace(COLORJS[COLORJS.index('const WHO='):COLORJS.index('const thumb=')], who + '\n')
    return f"""<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><style>[hidden]{{display:none!important}}body{{margin:0}}</style></head><body>
<!-- 大橋運動會 賽跑 第{lesson}節 教學步驟 {VER} · {DATE} · 大橋國小 資訊課 · 四年級（{CREDIT}） -->
<title>運動會賽跑 第{lesson}節</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC:wght@400;700&family=Noto+Sans+TC:wght@400;500;700&family=JetBrains+Mono:wght@500;700&display=swap">
{CSS}
<style>.series a.ilcpill{{background:#3d6fd8;border-color:#3d6fd8;color:#fff;font-weight:700}}.keys .btn{{min-width:56px;font-weight:700}}.stage{{cursor:default}}</style>
<div class="wrap">
<header class="top">
  <div>
    <div class="eyebrow">SCRATCH 3 · 資訊課 · 四年級 · 大橋運動會系列</div>
    <h1>運動會賽跑 第{lesson}節<small>{TITLES[lesson]}</small></h1>
    <p class="credit">{body['lead']}</p>
    <p class="credit">{CREDIT}</p>
    <nav class="series" aria-label="運動會賽跑各節">{series}</nav>
  </div>
  <div class="meta">
    <span class="chip">建議 1 節課</span>
    <span class="chip">{body['chip']}</span>
    <button class="btn solid" id="presentBtn" type="button">投影模式（一次一步）</button>
  </div>
</header>
<div class="tabbar" role="tablist"><button type="button" role="tab" data-k="lesson" aria-selected="true">教學步驟</button><button type="button" role="tab" data-k="skills" aria-selected="false">技能統整（累計）</button></div>
<div id="tabLesson">
<div class="hero">
  <div class="stagebox">
    <div class="stagebar">
      <span class="ib" id="flagBtn" title="綠旗：開始" role="button" tabindex="0" aria-label="綠旗開始"><svg width="18" height="18" viewBox="0 0 24 24"><path d="M5 22V3" stroke="#45993D" stroke-width="2.4" stroke-linecap="round"/><path d="M6 4c4-3 7 3 12 0v10c-5 3-8-3-12 0z" fill="#4CBF56" stroke="#45993D" stroke-width="1.6" stroke-linejoin="round"/></svg></span>
      <span class="ib" id="stopBtn" title="停止" role="button" tabindex="0" aria-label="停止"><svg width="16" height="16" viewBox="0 0 24 24"><path d="M7 2h10l5 5v10l-5 5H7l-5-5V7z" fill="#EC5959"/></svg></span>
      <span>{body['stagehint']}</span>
    </div>
    <div class="stage" id="stage"><div class="inner" id="inner">
      <img class="bd" alt="" src="{BD}">
      <img class="sp" alt="終點" src="files/sports/finish.svg" style="left:{240+199-4*0.7}px;top:{180+67-161*0.7}px;width:{8*0.7}px;height:{312*0.7}px">
      {sprites}
      {mons}
    </div></div>
    <div class="keys">{keysbtn}</div>
    <div class="status" id="status">狀態：<b>還沒開始</b>（按綠旗）</div>
    <div class="ctl">{demo}</div>
  </div>
  <div class="goals">
    <h2>這一節學生會學到</h2>
    <ol>{goals}</ol>
    <div class="time"><div class="timeline">{timeline}</div>
      <p style="font-size:14px;color:var(--muted);margin-top:8px">{summary}</p>
    </div>
  </div>
</div>
<nav class="steps" id="nav"></nav>
{steps}
</div>
{SKILLTAB}
<footer><span>運動會賽跑 第{lesson}節：{TITLES[lesson]} 教學步驟 · {VER} · {DATE}</span><span>{CREDIT}</span></footer>
</div>
{PBAR}<script src="assets/scratch-blocks.js"></script>
<script>
{BLOCKJS}
{colorjs}
const TX=(x,y,s,o='')=>`<text x="${{x}}" y="${{y}}" font-family="Noto Sans TC, sans-serif" ${{o}}>${{s}}</text>`;
const ARW=(id,c)=>`<defs><marker id="${{id}}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="${{c}}"/></marker></defs>`;
const LN={lesson};const FIGS={{}};
{fig_turn()}
{fig_l1()}
{fig_bcast()}
document.querySelectorAll('[data-fig]').forEach(el=>{{el.innerHTML=FIGS[el.dataset.fig]();}});
{sim(lesson)}
{NAVJS}</script>
{TAIL}"""

def fig(script, who, cap): return f'<figure class="blocks" data-who="{who}"><div data-script="{script}"></div><figcaption>{cap}</figcaption></figure>'
def box(spr, figs): return f'<div class="sprbox" data-spr="{spr}"><div class="sprbody">{"".join(figs)}</div></div>'
def plain(script, cap): return f'<figure class="blocks"><div data-script="{script}"></div><figcaption>{cap}</figcaption></figure>'
def step(i, sid, sp, t, g, title, mins, chip, how, figs, quick=False):
    sp_attr = f' data-sp="{sp}"' if sp else ''
    return f"""<section class="step{' quick' if quick else ''}" id="{sid}"{sp_attr} data-t="{t}" data-g="{g}">
  <div class="shead"><span class="num">{i}</span><h2>{title}</h2><span class="chip">{mins} 分鐘</span>{f'<span class="chip old">{chip}</span>' if chip else ''}</div>
  <div class="cols"><div class="how stack">{how}</div><div class="fig">{figs}</div></div>
</section>"""
def ol(*items): return '<ol>' + ''.join(f'<li><span>{x}</span></li>' for x in items) + '</ol>'
def tryit(t): return f'<div class="note check"><b class="h">✔ 試試看</b>{t}</div>'
def note(kind, h, t): return f'<div class="note {kind}"><b class="h">{h}</b>{t}</div>'
def part(sp, tag, h): return f'<div class="part"{f" data-sp=\"{sp}\"" if sp else ""}><span class="tag">{tag}</span><h2>{h}</h2></div>'
def tl(*rows): return ''.join(f'<span class="mono">{a} 分</span><span>{b}</span><span>{c}</span>' for a, b, c in rows)
def dbg(rows): return '<table class="debug"><tr><th>發生什麼事</th><th>可能原因</th><th>怎麼修</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows) + '</table>'

OPEN = lambda f, desc: f"""<section class="step quick" id="s0" data-t="開學生檔" data-g="開始">
  <div class="shead"><span class="num">0</span><h2>打開老師給的學生檔</h2><span class="chip">2 分鐘</span><span class="chip old">學過</span></div>
  <p class="goal">開啟 <b>scratch.mit.edu</b> → <span class="ui">創造</span> → <span class="ui">檔案</span> → <span class="ui">從你的電腦挑選</span>，選 <b class="mono">{f}</b>。{desc}</p>
  <div class="note warn"><b class="h">要用網頁版 Scratch 開</b>角色的圖是 Scratch 角色庫的，用網頁版打開時才會自動載入。</div>
</section>"""
SAVE = lambda n, extra='': f"""<section class="step quick" id="sSave" data-t="存檔" data-g="收尾">
  <div class="shead"><span class="num">{n}</span><h2>存檔</h2><span class="chip">2 分鐘</span><span class="chip old">學過</span></div>
  <p class="goal"><span class="ui">檔案</span> → <span class="ui">下載到你的電腦</span>，檔名 <b class="mono">運動會賽跑_座號姓名.sb3</b>。<b>下一節會接著用這個檔案</b>，一定要存好。{extra}</p>
</section>"""

L1 = dict(
    lead='這一節慢慢來：男生站到跑道左邊，左腳按 z、右腳按 x，輪流按才會往前跑。終點和計時下一節再做。',
    chip='沒有新積木・全部學過',
    stagehint='按綠旗開始：輪流按 Z、X（手機按下面的按鈕）',
    goals='<li>用 <b>變數</b> 記住「現在輪到按哪個鍵」：<span class="cat c-data">男生要按</span> 是 Z 才能按 z，按完換成 X。</li><li>用 <span class="cat c-control">如果 ◇ 那麼</span>＋<span class="cat c-op">（ ）＝（ ）</span> 檢查有沒有按對鍵，<b>一定要輪流按</b>才會跑。</li><li>用 <b>定位到 x: y:</b> 回到起跑位置：<b>x 是左右、y 是上下</b>。</li>',
    timeline=tl(('6', '試玩、開學生檔、看懂遊戲', '步驟 0、★'), ('10', '① 回到起跑位置、先輪到左腳', '步驟 1'), ('12', '② 按 z（左腳）', '步驟 2'), ('6', '③ 按 x（右腳）', '步驟 3'), ('6', '對答案、除錯、挑戰、存檔', '步驟 4–7')),
    summary='這一節<b>沒有新積木</b>，全部都是學過的；新的是「用變數記住輪到哪個鍵」這個想法。每個步驟的顏色＝要點的角色。',
    steps=OPEN('運動會賽跑_第1節_學生檔.sb3', '角色區有 <b>男生</b>（5 個走路造型）、<b>終點</b>、copyright 3 個角色；變數 <b>男生要按</b> 老師已經建立好了。')
    + """<section class="step quick" id="sMap" data-t="看懂遊戲" data-g="開始">
  <div class="shead"><span class="num">★</span><h2>先看懂：這個遊戲怎麼玩？</h2><span class="chip">3 分鐘</span></div>
  <p class="goal">男生站在<b>跑道最左邊</b>，左腳按 <b>z</b>、右腳按 <b>x</b>，一步一步往前跑。這一節先寫 <b>①②③ 三段</b>，<b>全部寫在「男生」身上</b>；④ 碰到終點說秒數，下一節再寫。</p>
  <figure><div data-fig="map1"></div><figcaption>這一節寫 ①②③；灰色的 ④ 下一節寫</figcaption></figure>
</section>"""
    + part('b', '男生', '① 準備起跑')
    + step(1, 's1', 'b', '回起點', '男生', '① 綠旗：回到起跑位置、先輪到左腳', 10, '學過的積木',
           ol('點 <b>男生</b>，拖 <b>當綠旗被點擊</b>。', '接 <b>定位到 x:（-202） y:（22）</b>：男生回到跑道最左邊的起跑位置（看右邊的座標圖）。', '接 <b>變數（男生要按）設為（Z）</b>。變數記的是<b>下一步要跨的腳</b>：起跑時<b>右腳已經在前面了</b>，下一步要跨的是<b>左腳</b>，所以設 <b>Z</b>。看右邊的起跑姿勢圖。', '最後接 <b>說出（輪流按 Z、X，跑到終點！）持續 2 秒</b>。')
           + note('tip', '座標怎麼看？', '<b>x 是左右</b>：越小越左邊，-202 就在最左邊的起跑處。<b>y 是上下</b>：22 是男生那一道。下一節女生也從 <b>x -202</b> 出發（同一條起跑線），<b>只有 y 不一樣</b>：-80。')
           + note('check', '小技巧：數字不用自己算', '先把男生<b>拖到起跑的地方</b>，左邊積木區的「定位到 x: y:」數字會自動變成男生現在的位置，直接拖出來用！')
           + tryit('把男生拖到舞台中間，再按<b>綠旗</b> → 男生會回到最左邊的起跑位置，說「輪流按 Z、X，跑到終點！」。'),
           fig('b1a', 'b', '男生 ①：回到起跑位置、先輪到 Z') + '<figure><div data-fig="xy"></div><figcaption>x 一樣、y 不同：男生、女生從同一條起跑線出發</figcaption></figure>' + '<figure><div data-fig="stance"></div><figcaption>變數記的是下一步要跨的腳：右腳已經在前面了，下一步跨左腳 → 設 Z</figcaption></figure>' + '<figure><div data-fig="var1"></div><figcaption>變數「男生要按」：記住現在輪到哪一隻腳</figcaption></figure>')
    + part('b', '男生', '②③ 輪流踏：左腳 z、右腳 x')
    + step(2, 's2', 'b', '按 z 左腳', '男生', '② 按 z（左腳）：輪到左腳才往前', 12, '學過的積木',
           ol('想像 <b>z 是左腳</b>、<b>x 是右腳</b>：跑步要左、右輪流踏。', '拖 <b>當（z）鍵被按下</b>（下拉選單選 <b>z</b>）＝ 踏左腳。', '接 <b>如果 ◇ 那麼</b>，六角形放 <b>（男生要按）＝（Z）</b>：現在輪到左腳嗎？', '「如果」裡面放 3 塊：<b>移動 10 點</b>（往前一步）、<b>造型換成下一個</b>（腳會動）、<b>變數 男生要按 設為 X</b>（下一步換右腳）。')
           + note('check', '為什麼要設為 X？', '左腳踏完，下一步一定是右腳。變數「男生要按」就是在記<b>下一步該哪一隻腳</b>；所以<b>一直按 z、按著不放都跑不動</b>，一定要 z、x 輪流按。')
           + tryit('按綠旗，再按一下 <b>z</b> → 男生往前一步。<b>再按 z → 不會動</b>，這樣才是對的！因為現在輪到右腳（x），x 的程式下一步才寫。'),
           fig('bz', 'b', '男生 ②：按 z') + '<figure><div data-fig="turn"></div><figcaption>z＝左腳、x＝右腳：變數「男生要按」記住下一步該哪一隻腳</figcaption></figure>')
    + step(3, 's3', 'b', '按 x 右腳', '男生', '③ 按 x（右腳）：複製 ② 再改 3 個地方', 6, '學過的操作',
           ol('在步驟 2 的程式最上面（帽子積木）按右鍵 → <b>複製</b>，放在旁邊。', '照右邊的圖改 <b>3 個地方</b>：① z → <b>x</b>　② ＝ Z → <b>＝ X</b>　③ 設為 X → <b>設為 Z</b>。')
           + note('warn', '大寫還是小寫？', '變數裡打大寫 Z、X 比較清楚；Scratch 比對「＝」時大小寫都算一樣。')
           + tryit('按綠旗，<b>z、x、z、x</b> 輪流按 → 男生一直往前跑，腳也會動！一直按同一個鍵 → 不會動。跑過終點線還不會停，<b>下一節</b>再加。'),
           '<figure><div data-fig="diff"></div><figcaption>② 和 ③ 只差這 3 個地方</figcaption></figure>' + fig('bx', 'b', '男生 ③：按 x（改好的樣子）'))
    + part('', '整合', '對答案、除錯、挑戰、存檔')
    + f"""<section class="step" id="s5" data-t="完整程式" data-g="收尾">
  <div class="shead"><span class="num">4</span><h2>每個角色的完整程式</h2><span class="chip">2 分鐘</span></div>
  <p class="goal">這一節只有 <b>男生</b> 有程式（3 段）。終點不用寫程式。</p>
  {box('b', [plain('b1a', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③')])}
</section>
<section class="step" id="s6" data-t="除錯" data-g="收尾">
  <div class="shead"><span class="num">5</span><h2>測試與除錯</h2><span class="chip">2 分鐘</span></div>
  {dbg([('按 z 完全不會動', '「男生要按」沒有先設為 Z，或 ＝ 右邊打錯字', '步驟 1 設為 Z；＝ 右邊打 Z'), ('按一下 z 就不會再動', '按 x 的程式還是寫「＝ Z」', '步驟 3 改成 ＝ X'), ('一直按 z 也會跑', '如果裡面沒有「設為 X」', '加上 男生要按 設為 X'), ('開始時不在最左邊', '定位到 的 x、y 打錯', '定位到 x: -202　y: 22')])}
  <p style="margin-top:8px">☐ 一直按同一個鍵不會跑　☐ 輪流按會跑、腳會動　☐ 再按綠旗回到起跑位置</p>
</section>
<section class="step" id="s7" data-t="挑戰" data-g="收尾">
  <div class="shead"><span class="num">6</span><h2>挑戰任務</h2><span class="chip">做完的同學</span></div>
  <div class="cols"><div class="how stack">{ol('<b>移動 10 點</b> 改成 <b>15</b>：每一步跨更大！', '開頭說的話改成你自己的加油口號。', '跟隔壁同學比，誰先跑到黑色終點線？')}</div><div class="fig">{plain('ch1', '挑戰 1')}</div></div>
</section>
{SAVE(7)}""")

L2 = dict(
    lead='男生碰到終點會說出跑了幾秒；女生也加入：男生按 Z、X，女生按 1、2，兩個人一起比賽，先到終點的人說出秒數！',
    chip='沒有新積木・全部學過',
    stagehint='按綠旗：男生輪流按 Z、X，女生輪流按 1、2（手機按下面的按鈕）',
    goals='<li>用 <span class="cat c-control">等待直到 ◇</span>＋<span class="cat c-sensing">碰到（終點）？</span>：一直等，等到碰到終點。</li><li>用 <span class="cat c-sensing">計時器重置</span> 和 <span class="cat c-sensing">計時器</span> 記錄跑了幾秒。</li><li>把程式<b>拖到另一個角色身上</b>複製，再改按鍵和變數。</li><li>女生的起跑位置：<b>x 一樣、y 不同</b>。</li>',
    timeline=tl(('4', '開學生檔、看懂第 1 節的程式', '步驟 0–1'), ('5', '① 加上計時器重置', '步驟 2'), ('10', '④ 碰到終點說出秒數', '步驟 3'), ('14', '女生：拖曳複製再改', '步驟 4'), ('7', '對答案、除錯、挑戰、存檔', '步驟 5–8')),
    summary='這一節<b>沒有新積木</b>：等待直到、碰到、計時器都學過。每個步驟的顏色＝要點的角色。',
    steps=OPEN('運動會賽跑_第2節_學生檔.sb3', '這是第 1 節做完的檔案，再加上 <b>女生</b>（4 個走路造型，還沒有程式）；變數 <b>女生要按</b> 老師已經建立好了。')
    + f"""<section class="step quick" id="s1" data-t="看懂第1節" data-g="開始">
  <div class="shead"><span class="num">1</span><h2>看懂已經寫好的程式</h2><span class="chip">2 分鐘</span><span class="chip old">第 1 節做的</span></div>
  <p class="goal">按綠旗，輪流按 z、x：男生會跑，但<b>跑過終點也不會停</b>。這一節要讓他碰到終點就說出秒數，再讓女生加入。</p>
  {box('b', [plain('b1a', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③')])}
</section>"""
    + part('b', '男生', '計時：從起跑開始算')
    + step(2, 's2', 'b', '計時器歸零', '男生', '男生 ①：加上「計時器重置」', 5, '學過的積木',
           ol('點 <b>男生</b>，找到程式 ①。', '在 <b>變數 男生要按 設為 Z</b> 下面，插入 <b>計時器重置</b>（偵測類）：碼錶歸零，從 0 秒開始算。')
           + tryit('按綠旗，看舞台左上角：勾選偵測類「計時器」前面的方框，會看到秒數從 0 開始跑。'),
           fig('b1', 'b', '男生 ①：加上計時器重置'))
    + part('b', '男生', '④ 跑到終點')
    + step(3, 's3', 'b', '終點', '男生', '男生 ④：碰到終點，說出跑了幾秒', 10, '學過的積木',
           ol('再拖一個 <b>當綠旗被點擊</b>（男生身上可以有好幾個綠旗程式，會同時開始）。', '接 <b>等待直到 ◇</b>，六角形放 <b>碰到（終點）？</b>：一直等，等到男生碰到黑色終點線。', '接 <b>說出（ ）持續 3 秒</b>，把橢圓形的 <b>計時器</b> 拖進白色格子（看右邊的圖）。', '最後接 <b>停止全部</b>：比賽結束。')
           + tryit('按綠旗，輪流按 z、x 跑到終點 → 男生說出秒數（例如 8.53），然後全部停止。再按綠旗可以重跑一次！'),
           fig('b4', 'b', '男生 ④：碰到終點，說出跑了幾秒') + '<figure><div data-fig="timer"></div><figcaption>把「計時器」放進「說出」的白色格子</figcaption></figure>')
    + part('g', '女生', '女生加入：複製男生的程式')
    + step(4, 's4', 'g', '女生', '女生', '女生：拖曳複製男生的 4 段程式，再改', 14, '新的操作',
           ol('點 <b>男生</b>，把每一段程式<b>拖到下面角色區的「女生」身上</b>放開（女生會晃一下＝複製成功）。4 段都拖。', '點 <b>女生</b>，程式疊在一起的話按右鍵 <span class="ui">整理積木</span>。', '女生 ①：定位到的 <b>y 改成 -80</b>（x 一樣 -202）；變數選 <b>女生要按</b>，設為 <b>1</b>。', '女生 ②③：按鍵 z → <b>1</b>、x → <b>2</b>；變數都選 <b>女生要按</b>；Z → <b>1</b>、X → <b>2</b>。', '女生 ④：<b>不用改</b>（終點、計時器都一樣）。')
           + note('warn', '最容易錯', '變數下拉選單要改成 <b>女生要按</b>！沒改的話，女生按 1、2 會去改男生的變數，兩個人都跑不動。')
           + tryit('按綠旗，兩個人一起：男生按 z、x，女生按 1、2。<b>先碰到終點的人</b>會說出秒數，然後全部停止。'),
           '<figure><div data-fig="xy"></div><figcaption>x 一樣、y 不同：女生 y 是 -80</figcaption></figure>' + fig('g1a', 'g', '女生 ①') + fig('g1k', 'g', '女生 ②：按 1') + fig('g2k', 'g', '女生 ③：按 2') + fig('g4a', 'g', '女生 ④（跟男生一樣）'))
    + part('', '整合', '對答案、除錯、挑戰、存檔')
    + f"""<section class="step" id="s5" data-t="完整程式" data-g="收尾">
  <div class="shead"><span class="num">5</span><h2>每個角色的完整程式</h2><span class="chip">3 分鐘</span></div>
  <p class="goal">男生 4 段、女生 4 段。終點不用寫程式。</p>
  {box('b', [plain('b1', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③'), plain('b4', '男生 ④')])}
  {box('g', [plain('g1a', '女生 ①'), plain('g1k', '女生 ②'), plain('g2k', '女生 ③'), plain('g4a', '女生 ④')])}
</section>
<section class="step" id="s6" data-t="除錯" data-g="收尾">
  <div class="shead"><span class="num">6</span><h2>測試與除錯</h2><span class="chip">2 分鐘</span></div>
  {dbg([('碰到終點沒停', '等待直到 選成別的角色', '選 終點'), ('說出的秒數一直很大', '沒有「計時器重置」', '① 加上 計時器重置'), ('女生按 1、2 不會動', '女生的變數還是「男生要按」，或設為 Z', '下拉選 女生要按，設為 1'), ('女生開始時跑到男生那一道', '定位到的 y 還是 22', 'y 改成 -80（x 不用改）'), ('按 1 女生不動、按 z 女生動', '女生的鍵沒改', 'z → 1、x → 2')])}
  <p style="margin-top:8px">☐ 碰到終點說出秒數　☐ 女生站在下面那一道　☐ 女生按 1、2 會跑　☐ 先到的人說出秒數後停止</p>
</section>
<section class="step" id="s7" data-t="挑戰" data-g="收尾">
  <div class="shead"><span class="num">7</span><h2>挑戰任務</h2><span class="chip">做完的同學</span></div>
  <div class="cols"><div class="how stack">{ol('女生改成按 <b>9、0</b>：要改哪幾個地方？', '跟同學兩人一台電腦比賽，誰的秒數最少？')}</div><div class="fig"></div></div>
</section>
{SAVE(8)}""")

L3 = dict(
    lead='加入裁判：喊「各就位、預備、GO！」之後才能跑，不能偷跑；先碰到終點的人說「我贏了！」，裁判說出秒數。',
    chip='沒有新積木・全部學過',
    stagehint='按綠旗：等裁判喊 GO！男生按 Z、X，女生按 1、2（手機按下面的按鈕）',
    goals='<li>用 <span class="cat c-event">廣播訊息（開始）</span> 當發令槍：裁判喊 GO，男生女生<b>收到訊息</b>才可以跑。</li><li>變數設為 <b>不能跑</b>：還沒開始、比賽結束後，按鍵都沒有用（不能偷跑）。</li><li>先碰到終點的人 <b>廣播 比賽結束</b>，裁判說出秒數、停止全部。</li><li>男生改好，女生也照樣改：<b>同樣的改法做兩次</b>。</li>',
    timeline=tl(('4', '開學生檔、看懂第 2 節的程式', '步驟 0–1'), ('8', '裁判：各就位、預備、GO、廣播開始', '步驟 2'), ('12', '男生：不能偷跑、收到開始才跑、比賽結束', '步驟 3–5'), ('3', '裁判說出秒數', '步驟 6'), ('8', '女生也照樣改', '步驟 7'), ('5', '對答案、除錯、存檔', '步驟 8–11')),
    summary='這一節<b>沒有新積木</b>：廣播、當收到訊息、等待直到都在太空保衛戰學過。每個步驟的顏色＝要點的角色。',
    steps=OPEN('運動會賽跑_第3節_學生檔.sb3', '這是第 2 節做完的檔案，再加上 <b>裁判</b> 角色（還沒有程式）。裁判身上有老師錄的「各就位」「預備」「起跑槍聲」音效。')
    + f"""<section class="step quick" id="s1" data-t="看懂第1節" data-g="開始">
  <div class="shead"><span class="num">1</span><h2>看懂已經寫好的程式</h2><span class="chip">2 分鐘</span><span class="chip old">第 2 節做的</span></div>
  <p class="goal">按綠旗：男生、女生一按就能跑（可以偷跑！），裁判還不會動。這一節要讓<b>裁判喊 GO 才能跑</b>。</p>
  {box('b', [plain('b1', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③'), plain('b4', '男生 ④')])}
  {box('g', [plain('g1a', '女生 ①'), plain('g1k', '女生 ②'), plain('g2k', '女生 ③'), plain('g4a', '女生 ④')])}
</section>"""
    + part('rf', '裁判', '發令：各就位、預備、GO')
    + step(2, 's2', 'rf', '裁判發令', '裁判', '裁判喊 GO，廣播「開始」', 8, '學過的積木',
           ol('點 <b>裁判</b>，拖 <b>當綠旗被點擊</b>。', '接 <b>播放音效 各就位</b>、<b>說出 各就位 持續 2 秒</b>；再一組 <b>預備</b>。', '接 <b>播放音效 起跑槍聲</b>、<b>說出 GO！ 持續 0.5 秒</b>。', '接 <b>計時器重置</b>（從開跑那一刻開始算）。', '接 <b>廣播訊息</b>，下拉選 <span class="ui">新的訊息</span>，打 <b>開始</b>。'),
           fig('r1', 'rf', '裁判 ①：各就位、預備、GO，廣播開始') + '<figure><div data-fig="bcast"></div><figcaption>廣播就像發令槍：一喊，有在聽「當收到訊息 開始」的角色都開始</figcaption></figure>')
    + part('b', '男生', '改成比賽版')
    + step(3, 's3', 'b', '不能偷跑', '男生', '男生 ①：一開始「不能跑」', 3, '改學過的程式',
           ol('在男生 ① 把 <b>男生要按 設為 Z</b> 改成 <b>設為 不能跑</b>。', '把 <b>計時器重置</b> 拖回左邊積木區丟掉（裁判已經負責了）。')
           + note('check', '為什麼要設為 不能跑？', '男生要按 不是 Z 也不是 X，按 z、x 的「如果」都不成立 → <b>裁判喊 GO 之前怎麼按都不會動</b>。'),
           fig('b1n', 'b', '男生 ①：改成 不能跑'))
    + step(4, 's4', 'b', '收到開始', '男生', '男生 ④：收到「開始」才可以跑', 5, '改學過的程式',
           ol('把男生 ④ 的 <b>當綠旗被點擊</b> 換成 <b>當收到訊息 開始</b>。', '下面先接 <b>變數 男生要按 設為 Z</b>（現在可以跑了）。', '<b>等待直到 碰到終點</b> 後面：拿掉「說出 計時器」和「停止全部」，改接 <b>廣播訊息 比賽結束</b>（新的訊息）、<b>說出 我贏了！ 持續 3 秒</b>。'),
           fig('b4n', 'b', '男生 ④：收到開始才跑，先到終點就廣播比賽結束'))
    + step(5, 's5', 'b', '比賽結束', '男生', '男生 ⑤：比賽結束就不能再跑', 2, '學過的積木',
           ol('拖 <b>當收到訊息 比賽結束</b>。', '接 <b>變數 男生要按 設為 不能跑</b>。'),
           fig('b5', 'b', '男生 ⑤：比賽結束，按鍵沒用了'), quick=False)
    + part('rf', '裁判', '說出成績')
    + step(6, 's6', 'rf', '裁判報秒數', '裁判', '裁判 ②：收到「比賽結束」說出秒數', 2, '學過的積木',
           ol('點 <b>裁判</b>，拖 <b>當收到訊息 比賽結束</b>。', '接 <b>說出（計時器）持續 3 秒</b>，最後接 <b>停止全部</b>。'),
           fig('r2', 'rf', '裁判 ②：說出秒數、停止全部'))
    + part('g', '女生', '女生也照樣改')
    + step(7, 's7', 'g', '女生', '女生', '女生：照步驟 3～5 再改一次', 8, '改學過的程式',
           ol('女生 ①：<b>女生要按 設為 1</b> 改成 <b>設為 不能跑</b>，拿掉 <b>計時器重置</b>。', '女生 ④：帽子換成 <b>當收到訊息 開始</b>，接 <b>女生要按 設為 1</b>；終點後面改成 <b>廣播訊息 比賽結束</b>、<b>說出 我贏了！持續 3 秒</b>。', '女生 ⑤：把男生 ⑤ <b>拖到角色區的「女生」身上</b>複製，再把變數改成 <b>女生要按</b>。')
           + note('warn', '最容易錯', '女生的變數都要選 <b>女生要按</b>，設的值是 <b>1</b>（不是 Z）！'),
           fig('g1', 'g', '女生 ①') + fig('g4', 'g', '女生 ④') + fig('g5', 'g', '女生 ⑤'))
    + part('', '整合', '對答案、除錯、挑戰、存檔')
    + f"""<section class="step" id="s8" data-t="完整程式" data-g="收尾">
  <div class="shead"><span class="num">8</span><h2>每個角色的完整程式</h2><span class="chip">3 分鐘</span></div>
  <p class="goal">男生 5 段、女生 5 段、裁判 2 段。終點不用寫程式。</p>
  {box('b', [plain('b1n', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③'), plain('b4n', '男生 ④'), plain('b5', '男生 ⑤')])}
  {box('g', [plain('g1', '女生 ①'), plain('g1k', '女生 ②'), plain('g2k', '女生 ③'), plain('g4', '女生 ④'), plain('g5', '女生 ⑤')])}
  {box('rf', [plain('r1', '裁判 ①'), plain('r2', '裁判 ②')])}
</section>
<section class="step" id="s9" data-t="除錯" data-g="收尾">
  <div class="shead"><span class="num">9</span><h2>測試與除錯</h2><span class="chip">3 分鐘</span></div>
  {dbg([('裁判還沒喊 GO 就能跑', '① 還是設為 Z（或 1）', '改成 設為 不能跑'), ('GO 了還是不能跑', '④ 的帽子不是「當收到訊息 開始」，或沒有設為 Z／1', '換帽子、加 設為 Z（女生設為 1）'), ('女生 GO 了不會動', '女生 ④ 設成 Z 或變數選到男生要按', '女生要按 設為 1'), ('有人到終點了，另一個還能跑', '沒有 ⑤ 收到比賽結束 → 不能跑', '加上 ⑤'), ('裁判沒說秒數', '廣播的名字打錯（比賽結束）', '下拉選單選同一個訊息')])}
  <p style="margin-top:8px">☐ GO 之前按鍵不會動　☐ 男生、女生各自輪流按會跑　☐ 先到的人說我贏了　☐ 裁判說出秒數後停止</p>
</section>
<section class="step" id="s10" data-t="挑戰" data-g="收尾">
  <div class="shead"><span class="num">10</span><h2>挑戰任務</h2><span class="chip">做完的同學</span></div>
  <div class="cols"><div class="how stack">{ol('裁判 ② 前面加 <b>說出 大橋加油！持續 3 秒</b>。', '女生改成按 <b>9、0</b>：要改哪幾個地方？', '跟同學兩人一台電腦比賽！')}</div><div class="fig">{plain('ch2', '挑戰 1')}</div></div>
</section>
{SAVE(11, '下一節要換成大橋運動會的角色。')}""")

L4 = dict(
    lead='程式都寫好了！最後把男生、女生、裁判換成「大橋運動會」的角色造型，程式完全不用改。',
    chip='沒有新積木・換造型',
    stagehint='按綠旗：等吉祥物喊 GO！男生按 Z、X，女生按 1、2（手機按下面的按鈕）',
    goals='<li>在 <b>造型分頁</b> 換成大橋運動會的角色：<b>程式完全不用改</b>，因為程式只認角色名字。</li><li><b>刪除</b>不要的造型：不然「造型換成下一個」又會換回舊的樣子。</li><li>調整 <b>尺寸</b>，讓角色剛好站在跑道上。</li><li>把作品 <b>上傳到宜蘭 Scratch</b>。</li>',
    timeline=tl(('3', '開學生檔', '步驟 0'), ('15', '男生、女生換成大橋造型、刪舊造型', '步驟 1–2'), ('6', '裁判換成吉祥物', '步驟 3'), ('6', '加上自己的創意', '步驟 4–5'), ('10', '存檔、上傳宜蘭 Scratch', '步驟 6'))
    , summary='這一節<b>不用寫新程式</b>：第 3 節的程式已經在學生檔裡。每個步驟的顏色＝要點的角色。',
    steps=OPEN('運動會賽跑_第4節_學生檔.sb3', '這是第 3 節做完的檔案。老師已經把大橋運動會的造型放進每個角色<b>造型分頁的最後面</b>：男生 →「大橋男生」、女生 →「大橋女生」、裁判 →「吉祥物」。')
    + part('b', '男生', '換成大橋男生')
    + step(1, 's1', 'b', '男生換造型', '換造型', '男生：換成「大橋男生」、刪掉舊造型', 8, '學過的操作',
           ol('點 <b>男生</b> → 上方 <span class="ui">造型</span> 分頁。', '最後一個是 <b>大橋男生</b>，<b>點一下</b>換成它。', '上面 5 個 jaime walking 造型：<b>右鍵 → 刪除</b>，只留下大橋男生。', '回 <span class="ui">程式</span> 分頁按綠旗，太大的話到角色區把 <b>尺寸</b> 改成 <b class="mono">40</b>。')
           + note('check', '為什麼要刪掉舊造型？', '程式裡有 <b>造型換成下一個</b>。沒刪的話，一按 z 又會換回 jaime 的樣子！'),
           '<figure><img src="files/sports/boy_q.svg" alt="大橋男生" style="height:150px;display:block;margin:auto"><figcaption>大橋男生</figcaption></figure>')
    + part('g', '女生', '換成大橋女生')
    + step(2, 's2', 'g', '女生換造型', '換造型', '女生：換成「大橋女生」', 7, '跟步驟 1 一樣',
           ol('點 <b>女生</b> → <span class="ui">造型</span>，點最後的 <b>大橋女生</b>。', '刪掉 4 個 avery walking 造型。', '尺寸改成 <b class="mono">40</b>。'),
           '<figure><img src="files/sports/girl_q.svg" alt="大橋女生" style="height:150px;display:block;margin:auto"><figcaption>大橋女生</figcaption></figure>')
    + part('rf', '裁判', '換成吉祥物')
    + step(3, 's3', 'rf', '裁判換造型', '換造型', '裁判：換成大橋吉祥物', 6, '跟步驟 1 一樣',
           ol('點 <b>裁判</b> → <span class="ui">造型</span>，點最後的 <b>吉祥物</b>。', '刪掉 4 個 referee 造型。', '尺寸改成 <b class="mono">80</b>，把吉祥物拖到右下角。')
           + note('tip', '角色名字不用改', '角色還是叫「裁判」也沒關係：程式只認名字，不管長什麼樣子。'),
           '<figure><img src="files/sports/mascot.png" alt="吉祥物" style="height:120px;display:block;margin:auto"><figcaption>大橋吉祥物</figcaption></figure>')
    + part('', '創意', '加上自己的創意')
    + step(4, 's4', 'st', '換背景', '創意', '（選做）換另一張跑道背景', 3, '學過的操作',
           ol('點右下角 <b>舞台</b> → <span class="ui">背景</span> 分頁，有 2 張跑道背景。', '點一下想要的那張。'), '<figure><img src="files/sports/bd_track2.png" alt="跑道背景 2" style="width:100%;border-radius:8px"><figcaption>跑道背景 2</figcaption></figure>')
    + step(5, 's5', '', '改說的話', '創意', '（選做）改成你自己的加油口號', 3, '學過的操作',
           ol('男生、女生 ④ 的 <b>我贏了！</b> 改成你想說的話。', '「素材」角色裡有按鈕、彩帶等裝飾：點 <b>素材</b> → 角色區按 <span class="ui">顯示</span> 的眼睛，再到造型分頁挑一個，拖到舞台上當裝飾。'), plain('ch2', '例如：大橋加油！'))
    + f"""<section class="step" id="s6x" data-t="完整程式" data-g="收尾">
  <div class="shead"><span class="num">✓</span><h2>每個角色的完整程式（跟第 3 節一樣）</h2><span class="chip">查閱</span></div>
  <p class="goal">換造型<b>不用改程式</b>。對照看看有沒有不小心改到。</p>
  {box('b', [plain('b1n', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③'), plain('b4n', '男生 ④'), plain('b5', '男生 ⑤')])}
  {box('g', [plain('g1', '女生 ①'), plain('g1k', '女生 ②'), plain('g2k', '女生 ③'), plain('g4', '女生 ④'), plain('g5', '女生 ⑤')])}
  {box('rf', [plain('r1', '裁判 ①'), plain('r2', '裁判 ②')])}
</section>
<section class="step" id="sSave" data-t="上傳宜蘭" data-g="收尾">
  <div class="shead"><span class="num">6</span><h2>存檔，上傳到宜蘭 Scratch</h2><span class="chip">10 分鐘</span></div>
  <div class="cols"><div class="how stack">{ol('<span class="ui">檔案</span> → <span class="ui">下載到你的電腦</span>，檔名 <b class="mono">運動會賽跑_座號姓名.sb3</b>。', '打開 <a href="https://s3.ilc.edu.tw/curriculum/login" target="_blank" rel="noopener"><b>宜蘭 Scratch</b></a>（https://s3.ilc.edu.tw/curriculum/login），照 <a href="ilc-upload.html"><b>上傳教學</b></a> 一步一步做：<b>登入 → 新增專案 → 從你的電腦挑選 → 改名稱 → 儲存</b>。')}</div>
  <div class="fig"><p style="margin:0">☐ 三個角色都換成大橋造型　☐ 按鍵跑步時不會換回舊造型　☐ 已下載到電腦　☐ 已上傳到宜蘭 Scratch</p></div></div>
</section>""")
LESSON_BODY = {1: L1, 2: L2, 3: L3, 4: L4}

if __name__ == '__main__':
    for L in (1, 2, 3, 4):
        open(FILES[L], 'w', encoding='utf8').write(page(L))
        print('wrote', FILES[L])
