/* ilc-upload.js v1.1 · 2026-12-01（網址常駐顯示、每一步都附連結）；v1.0 · 2026-12-01：「登入並上傳到宜蘭 Scratch」分頁教學（圖：Cona 老師截圖，個資已遮）
   用法：<div id="ilcGuide"></div> ＋ <script src="assets/ilc-upload.js"></script>，或呼叫 ILCGuide.render(元素) */
(function(){
const URL='https://s3.ilc.edu.tw/curriculum/login';
const IMG='files/ilc/';
const STEPS=[
 {g:'登入',t:'打開網站，按「登入」',img:'01_登入按鈕.png',
  li:[`打開 <a href="${URL}" target="_blank" rel="noopener"><b>宜蘭 Scratch3</b></a>（s3.ilc.edu.tw）。`,'按右上角黃色列的 <span class="ui">登入</span>。','再按藍框的 <span class="ui">教育雲端帳號登入</span>。'],
  tip:'下面的「EIP 登入」帳號密碼格子<b>不要打</b>，我們用教育雲登入。'},
 {g:'登入',t:'按「使用縣市帳號登入」',img:'02_教育雲登入頁.png',
  li:['這一頁的帳號密碼<b>先不要打</b>。','往下找到紅色的 <span class="ui">使用縣市帳號登入</span>，按下去。'],
  tip:'我們是臺南市的學生，要用「縣市帳號」登入。'},
 {g:'登入',t:'選「臺南市」',img:'03_選臺南市.png',
  li:['跳出一張全台灣縣市的表。','找到第三排的 <span class="ui">臺南市</span>，按下去。'],
  tip:'不要按到旁邊的「嘉義市」「高雄市」喔！'},
 {g:'登入',t:'輸入臺南市帳號、密碼',img:'04_OpenID帳密.png',
  li:['出現「臺南市教育局 OpenID 認證服務」。','選 <span class="ui">直接輸入帳號</span>，輸入你的帳號（<b>@tn.edu.tw 前面</b>那一段）。','輸入密碼，按 <span class="ui">下一步</span>。'],
  tip:'記不得帳號？可以改選「輸入年級班級座號（僅學生適用）」，或問老師。<b>密碼不要給別人看。</b>'},
 {g:'登入',t:'確認登入',img:'05_確認登入.png',
  li:['看到「您即將登入」，下面有你的帳號和姓名。','確認是自己，按藍色的 <span class="ui">登入</span>。'],
  tip:'如果名字不是你，按「取消」，再從第 1 步重來。'},
 {g:'登入',t:'同意授權（第一次才會出現）',img:'06_同意授權.png',
  li:['第一次登入會問「請求您的授權項目」。','按 <span class="ui">同意授權</span>。'],
  tip:'下次登入就不會再問，直接進到網站。'},
 {g:'上傳作品',t:'按「新增專案 +」',img:'07_新增專案.png',
  li:['登入成功，右上角會出現<b>你的名字</b>。','在 <span class="ui">我的專案</span> 旁邊，按 <span class="ui">新增專案 ＋</span>。'],
  tip:'下面的格子是你以前做過的專案。'},
 {g:'上傳作品',t:'檔案 →「從你的電腦挑選」',img:'08_從電腦挑選.png',
  li:['打開 Scratch 編輯器後，點上方的 <span class="ui">檔案</span> 圖示（紙張那個）。','選 <span class="ui">從你的電腦挑選</span>。','找到你存好的 <b class="mono">太空保衛戰_完成_座號姓名.sb3</b>，按 <span class="ui">開啟</span>。'],
  tip:'跳出「要取代目前專案嗎？」按 <b>確定</b>。打開後先按綠旗試玩一次。'},
 {g:'上傳作品',t:'改專案名稱，按「儲存」',img:'09_改名儲存.png',
  li:['點上方紫色的專案名稱（Untitled-⋯），改成 <b class="mono">太空保衛戰_座號姓名</b>。','再點 <span class="ui">檔案</span> → <span class="ui">儲存</span>。','按 <span class="ui">切換到專案頁面</span>，回到「我的專案」，看到新的作品就完成了！'],
  tip:'沒按「儲存」就關掉，作品不會留在宜蘭 Scratch 上。'}
];
const CSS=`.ilc{--ilc:#3d6fd8}
.ilc .ilc-top{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:4px 0 12px}
.ilc .ilc-top a.go{display:inline-block;background:var(--ilc);color:#fff;text-decoration:none;font-weight:700;padding:8px 16px;border-radius:8px}
.ilc .ilc-groups{display:flex;gap:6px;margin-bottom:6px}
.ilc .ilc-groups button{font:inherit;font-weight:700;border:2px solid var(--ilc);background:#fff;color:var(--ilc);border-radius:999px;padding:5px 16px;cursor:pointer}
.ilc .ilc-groups button[aria-selected="true"]{background:var(--ilc);color:#fff}
.ilc .ilc-tabs{display:flex;flex-wrap:wrap;gap:4px;border-bottom:2px solid #d9dde8;margin-bottom:12px}
.ilc .ilc-tabs button{font:inherit;font-size:14px;border:0;background:none;padding:8px 10px;border-bottom:3px solid transparent;margin-bottom:-2px;cursor:pointer;color:#666}
.ilc .ilc-tabs button b{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#e6eaf4;color:#334;margin-right:4px;font-size:12px}
.ilc .ilc-tabs button[aria-selected="true"]{color:var(--ilc);border-bottom-color:var(--ilc);font-weight:700}
.ilc .ilc-tabs button[aria-selected="true"] b{background:var(--ilc);color:#fff}
.ilc .ilc-page{display:grid;grid-template-columns:minmax(260px,1fr) minmax(0,1.6fr);gap:20px;align-items:start}
@media(max-width:820px){.ilc .ilc-page{grid-template-columns:1fr}}
.ilc .ilc-page h3{font-size:22px;margin:0 0 10px}
.ilc .ilc-page ol{margin:0 0 12px;padding-left:22px;font-size:17px;line-height:1.8}
.ilc .ilc-tip{background:#fff7e0;border-left:4px solid #f2b705;padding:8px 12px;border-radius:6px;font-size:15px}
.ilc .ilc-img{border:1px solid #d9dde8;border-radius:10px;overflow:hidden;background:#fff}
.ilc .ilc-img img{display:block;width:100%;height:auto}
.ilc .ilc-nav{display:flex;justify-content:space-between;align-items:center;margin-top:14px}
.ilc .ilc-nav button{font:inherit;font-weight:700;border:0;border-radius:8px;padding:9px 18px;background:var(--ilc);color:#fff;cursor:pointer}
.ilc .ilc-nav button:disabled{opacity:.35;cursor:default}
.ilc .ilc-url{font-weight:700}.ilc .ilc-url a,.ilc .ilc-link a{color:var(--ilc);word-break:break-all}.ilc .ilc-link{margin:10px 0 0;font-size:15px}
.ilc .ui{display:inline-block;padding:0 6px;border:1px solid #c8cfdf;border-radius:5px;background:#f4f6fb;font-weight:700}`;
function render(el){
  if(!document.getElementById('ilcCss')){const s=document.createElement('style');s.id='ilcCss';s.textContent=CSS;document.head.appendChild(s);}
  el.classList.add('ilc');
  const groups=[...new Set(STEPS.map(s=>s.g))];
  el.innerHTML=`<div class="ilc-top"><a class="go" href="${URL}" target="_blank" rel="noopener">打開宜蘭 Scratch ↗</a><span class="ilc-url">宜蘭 Scratch 網址：<a href="${URL}" target="_blank" rel="noopener">${URL}</a></span><span>先在自己電腦存好 sb3，再照下面一頁一頁做。</span></div>
  <div class="ilc-groups" role="tablist">${groups.map((g,i)=>`<button type="button" role="tab" data-g="${g}">${i+1}. ${g}</button>`).join('')}</div>
  <div class="ilc-tabs" role="tablist">${STEPS.map((s,i)=>`<button type="button" role="tab" data-i="${i}" data-g="${s.g}"><b>${i+1}</b>${s.t.replace(/（.*?）/,'')}</button>`).join('')}</div>
  <div class="ilc-body"></div>`;
  const body=el.querySelector('.ilc-body'),tabs=[...el.querySelectorAll('.ilc-tabs button')],gb=[...el.querySelectorAll('.ilc-groups button')];
  let cur=0;
  function show(i){cur=Math.max(0,Math.min(STEPS.length-1,i));const s=STEPS[cur];
    tabs.forEach((t,j)=>{t.setAttribute('aria-selected',String(j===cur));t.hidden=t.dataset.g!==s.g;});
    gb.forEach(b=>b.setAttribute('aria-selected',String(b.dataset.g===s.g)));
    body.innerHTML=`<div class="ilc-page"><div><h3>${cur+1}. ${s.t}</h3><ol>${s.li.map(x=>`<li>${x}</li>`).join('')}</ol><div class="ilc-tip">💡 ${s.tip}</div><p class="ilc-link">🔗 宜蘭 Scratch：<a href="${URL}" target="_blank" rel="noopener">s3.ilc.edu.tw/curriculum/login</a></p>
      <div class="ilc-nav"><button type="button" data-d="-1" ${cur?'':'disabled'}>← 上一步</button><span>${cur+1} / ${STEPS.length}</span><button type="button" data-d="1" ${cur<STEPS.length-1?'':'disabled'}>下一步 →</button></div></div>
      <div class="ilc-img"><img src="${IMG}${s.img}" alt="${s.t}"></div></div>`;
    body.querySelectorAll('.ilc-nav button').forEach(b=>b.onclick=()=>show(cur+ +b.dataset.d));}
  tabs.forEach(t=>t.onclick=()=>show(+t.dataset.i));
  gb.forEach(b=>b.onclick=()=>show(STEPS.findIndex(s=>s.g===b.dataset.g)));
  show(0);
}
window.ILCGuide={render,STEPS,URL};
const auto=document.getElementById('ilcGuide');if(auto)render(auto);
})();
