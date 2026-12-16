# -*- coding: utf-8 -*-
# 運動會賽跑「思考版」教學頁產生器 v3.0 · 2026-12-16
# 教學順序：先看示範 → 白話（排順序、想一想）→ 翻譯（4 個問題、去哪一類找）→ 流程圖 → 組積木
# 流程圖「驗證」通過，積木答案才會打開（參考 Cona 老師「大橋車站改造計畫」課程的架構）
# 用法：在 repo 根目錄執行 python3 tools/make_think_pages.py
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import make_sports_pages as M
from make_sports_pages import step, part, ol, note, tryit, fig, box, plain, dbg, tl, OPEN, SAVE

VER, DATE = 'v3.0', '2026-12-16'
OUT = 'sports-think-1.html'

def cat(c, name): return f'<span class="cat c-{c}">{name}</span>'

def astep(i, sid, sp, t, g, title, mins, goal, body, chip=''):
    sp_attr = f' data-sp="{sp}"' if sp else ''
    return f"""<section class="step" id="{sid}"{sp_attr} data-t="{t}" data-g="{g}">
  <div class="shead"><span class="num">{i}</span><h2>{title}</h2><span class="chip">{mins} 分鐘</span>{f'<span class="chip old">{chip}</span>' if chip else ''}</div>
  <p class="goal">{goal}</p>
  {body}
</section>"""

def lock(need, where, inner):
    return (f'<div class="lock" data-need="{need}"><div class="lockmsg">🔒 先完成<b>{where}</b>，按「驗證」通過，答案才會打開。'
            f'<button type="button" class="teach">老師直接打開</button></div>'
            f'<details class="ansd"><summary>看答案（積木）</summary>{inner}</details></div>')

# ---------- 1 排順序 ----------
ORDER = [  # (key, 文字, 動作)
    ('f', '🟢 按下綠旗', 'flag'),
    ('g', '男生回到跑道最左邊（起跑位置）', 'home'),
    ('mL', '記住：下一步要跨「左腳」', 'varL'),
    ('z', '⌨️ 按 z（左腳）', 'keyz'),
    ('r', '男生往前跑一步，腳動一下', 'run'),
    ('mR', '記住：下一步換「右腳」', 'varR'),
    ('x', '⌨️ 按 x（右腳）', 'keyx'),
    ('r', '男生往前跑一步，腳動一下', 'run'),
    ('mL', '記住：下一步換「左腳」', 'varL'),
]
def order_act():
    cards = ''.join(f'<button type="button" class="tcard" data-k="{k}" data-do="{d}">{t}</button>' for k, t, d in ORDER)
    return f"""<div class="act order" data-ans="{','.join(k for k, _, _ in ORDER)}" data-hint="想一想：起跑時右腳已經在前面，第一步要跨哪一隻腳？跨完一步以後，要先「記住」什麼？">
  <div class="lbl">卡片（點一下放進下面）</div><div class="pool">{cards}</div>
  <div class="lbl">按下綠旗以後，依序發生的事</div><ol class="slots"></ol>
  <div class="mini" aria-hidden="true"><div class="mtrack"><span class="runner">🏃</span><span class="mfin">🏁</span></div>
    <div class="mrow"><span class="mvar">變數「男生要按」（下一步要跨的腳）：<b>？</b></span><span class="mkey"></span></div></div>
  <div class="actbar"><button type="button" class="btn redo">再排一次</button><button type="button" class="btn solid check">驗證並模擬</button></div>
  <div class="fb" aria-live="polite"></div>
</div>"""

# ---------- 2 想一想 ----------
def quiz(q, opts):
    bs = ''.join(f'<button type="button" class="qopt" data-fb="{fb}"{" data-ok=1" if ok else ""}>{t}</button>' for t, ok, fb in opts)
    return f'<div class="act quiz"><div class="qq">{q}</div><div class="qopts">{bs}</div><div class="fb" aria-live="polite"></div></div>'

Q1 = quiz('男生剛用左腳（z）跑了一步。<b>如果再按一次 z</b>，會發生什麼事？', [
    ('再往前跑一步', False, '不對喔！這樣一直按 z 就能跑，不用輪流了。真正的跑步是左、右腳輪流。'),
    ('不會動，因為現在輪到右腳', True, '答對了！左腳跑完，下一步輪到右腳；<b>要輪到才可以跑</b>，這就是「條件」。'),
    ('跑回起跑位置', False, '不會喔，回起跑位置是按綠旗才會做的事。'),
])
Q2 = quiz('程式要怎麼知道「<b>現在輪到哪一隻腳</b>」？', [
    ('看男生現在的造型', False, '造型會一直換，不好判斷是哪隻腳。'),
    ('用一個變數把它<b>記住</b>', True, '答對了！白話裡出現「<b>記住</b>」，程式就要用 <b>變數</b>。老師已經幫你建好一個變數，叫「男生要按」。'),
    ('按鍵自己會知道', False, '按鍵只知道「被按了」，不知道上一步按了什麼。'),
])

# ---------- 3 翻譯機 ----------
COLS = [
    ('誰', ['男生', '舞台', '終點']),
    ('什麼時候', ['按下綠旗', '按下 z', '按下 x']),
    ('做什麼', ['回到起跑位置、記住下一步跨左腳', '跑一步、腳動一下、記住下一步換右腳', '跑一步、腳動一下、記住下一步換左腳', '說出跑了幾秒']),
    ('有沒有條件', ['沒有條件', '要輪到左腳（Z）才可以', '要輪到右腳（X）才可以']),
]
ROWS = [
    ('「按綠旗，男生回到起跑位置，準備跨左腳」', ['男生', '按下綠旗', '回到起跑位置、記住下一步跨左腳', '沒有條件']),
    ('「按 z，男生跑一步」', ['男生', '按下 z', '跑一步、腳動一下、記住下一步換右腳', '要輪到左腳（Z）才可以']),
    ('「按 x，男生跑一步」', ['男生', '按下 x', '跑一步、腳動一下、記住下一步換左腳', '要輪到右腳（X）才可以']),
]
def tr_act():
    head = '<tr><th>白話</th>' + ''.join(f'<th>{c}？</th>' for c, _ in COLS) + '</tr>'
    rows = ''
    for say, ans in ROWS:
        cells = ''
        for (c, opts), a in zip(COLS, ans):
            o = '<option value="">— 選 —</option>' + ''.join(f'<option>{x}</option>' for x in opts)
            cells += f'<td data-h="{c}？"><select data-a="{a}" aria-label="{c}">{o}</select></td>'
        rows += f'<tr><td class="say">{say}</td>{cells}</tr>'
    return f"""<div class="act tr" data-unlock="tr"><div class="tablewrap"><table class="trt">{head}{rows}</table></div>
  <div class="actbar"><button type="button" class="btn solid check">驗證</button></div><div class="fb" aria-live="polite"></div></div>"""

# ---------- 4 去哪一類找 ----------
CATS = [('event', '事件'), ('motion', '動作'), ('looks', '外觀'), ('control', '控制'), ('op', '運算'), ('data', '變數')]
CROWS = [('「按下綠旗的時候」', 'event'), ('「按下 z 的時候」', 'event'), ('「回到起跑位置」', 'motion'), ('「往前跑一步」', 'motion'),
         ('「腳動一下」（換下一個姿勢）', 'looks'), ('「說一句加油的話」', 'looks'), ('「<b>如果</b>輪到左腳，<b>才</b>可以跑」', 'control'),
         ('「是不是 Z？」（比一比一不一樣）', 'op'), ('「<b>記住</b>下一步要跨哪隻腳」', 'data')]
def col_act():
    chips = ''.join(f'<button type="button" class="cchip c-{c}" data-c="{c}">{n}</button>' for c, n in CATS)
    rows = ''.join(f'<div class="crow" data-a="{a}"><span class="say">{s}</span><span class="chips">{chips}</span></div>' for s, a in CROWS)
    card = '<table class="debug"><tr><th>白話裡出現…</th><th>去哪一類找</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [
        ('「當…的時候」「按下…」', cat('event', '事件（黃）')), ('「走、跑、回到…位置」', cat('motion', '動作（藍）')),
        ('「說、換樣子、出現、消失」', cat('looks', '外觀（紫）')), ('「如果…就…」「要…才可以」「一直」「等到」', cat('control', '控制（橘）')),
        ('「比一比：一樣嗎？大於？」', cat('op', '運算（綠）')), ('「碰到…了嗎？」「計時」', cat('sensing', '偵測（淺藍）')),
        ('「記住、算幾次、輪到誰」', cat('data', '變數（深橘）'))]) + '</table>'
    return f"""<div class="act col">{rows}
  <div class="actbar"><button type="button" class="btn solid check">驗證</button></div><div class="fb" aria-live="polite"></div></div>
<details class="hintd"><summary>需要提示？打開「翻譯機對照卡」</summary>{card}</details>"""

# ---------- 5、6 流程圖 ----------
BANK = [  # key, type, cat, 文字
    ('cZ', 'cond', 'op', '男生要按 ＝ Z ？'),
    ('cX', 'cond', 'op', '男生要按 ＝ X ？'),
    ('mv', 'act', 'motion', '往前移動 10 點'),
    ('nx', 'act', 'looks', '造型換成下一個（腳動）'),
    ('sX', 'act', 'data', '記住：男生要按 設為 X'),
    ('sZ', 'act', 'data', '記住：男生要按 設為 Z'),
    ('say', 'act', 'looks', '說出「我贏了！」'),
]
CN = dict(CATS)
def fc_act(key, hat, cond, acts, unlock):
    bank = ''.join(f'<button type="button" class="tcard" data-k="{k}" data-type="{t}" data-cn="{CN[c]}" style="--c:var(--{c})">{x}</button>' for k, t, c, x in BANK)
    slots = ''.join('<div class="slot" data-type="act"></div>' for _ in acts)
    return f"""<div class="act fc" data-cond="{cond}" data-acts="{','.join(acts)}" data-unlock="{unlock}">
  <div class="lbl">卡片（點一下就會放進流程圖；點流程圖裡的卡片會拿回來）</div><div class="bank">{bank}</div>
  <div class="chart">
    <div class="node hat">{hat}</div><div class="ar">↓</div>
    <div class="dia"><span class="dl">◇ 輪到這隻腳了嗎？</span><div class="slot" data-type="cond"></div></div>
    <div class="branch"><div class="yes"><div class="ar">↓ 是</div>{slots}</div>
      <div class="no"><div class="ar">→ 否</div><div class="node none">什麼都不做（不會動）</div></div></div>
  </div>
  <div class="actbar"><button type="button" class="btn redo">全部拿回來</button><button type="button" class="btn solid check">驗證</button></div>
  <div class="fb" aria-live="polite"></div>
</div>"""

FCZ = fc_act('z', '⌨️ 按下 z 的時候', 'cZ', ['mv', 'nx', 'sX'], 'fc1')
FCX = fc_act('x', '⌨️ 按下 x 的時候', 'cX', ['mv', 'nx', 'sZ'], 'fc2')

T1 = dict(
    lead='思考版：先用<b>白話</b>說出遊戲怎麼玩 → 當<b>翻譯機</b>，翻成程式要知道的事 → 畫<b>流程圖</b> → 最後才<b>組積木</b>。流程圖驗證通過，積木答案才會打開。',
    chip='沒有新積木・重點是先想再拼',
    stagehint='按綠旗開始：輪流按 Z、X（手機按下面的按鈕）',
    goals='<li><b>先想再拼</b>：把遊戲用白話說出來、排出順序。</li><li>當<b>翻譯機</b>：白話 → 誰？什麼時候？做什麼？有沒有條件？→ 去哪一類找積木。</li><li>自己發現：要「<b>記住</b>輪到哪隻腳」→ 用 <b>變數</b>；「<b>輪到才可以</b>」→ 用 <b>如果</b>。</li><li>畫好<b>流程圖</b>，再照流程圖組積木。</li>',
    timeline=tl(('5', '試玩、看示範', '★'), ('8', '白話：排順序、想一想', '步驟 1–2'), ('8', '翻譯：4 個問題、去哪一類找', '步驟 3–4'),
                ('8', '流程圖：按 z、按 x', '步驟 5–6'), ('12', '組積木、試玩', '步驟 7–9'), ('4', '對答案、除錯、存檔', '步驟 10–13')),
    summary='這一節<b>沒有新積木</b>，新的是「先想再拼」的方法：<b>白話 → 翻譯 → 流程圖 → 積木</b>。時間不夠可以分成 2 節：第 1 節做到流程圖，第 2 節組積木。',
    steps=OPEN('運動會賽跑_第1節_學生檔.sb3', '角色區有 <b>男生</b>（5 個走路造型）、<b>終點</b>、copyright 3 個角色；變數 <b>男生要按</b> 老師已經建立好了。<b>先不要寫程式</b>，跟著下面的步驟先想。')
    + astep('★', 'sDemo', '', '看示範', '開始', '先看示範：男生怎麼跑？', 5,
            '按下面的按鈕看示範動畫，或在上面的舞台自己玩玩看。看完用<b>自己的話</b>說說看：按什麼鍵？男生會怎樣？什麼時候<b>不會</b>動？',
            '<div class="actbar left"><button type="button" class="btn solid" data-demo>▶ 看示範動畫</button></div>'
            + note('tip', '老師提問（先不要說答案）', '「一直按 z，男生會跑嗎？」「為什麼要左右輪流？」讓學生先猜，下面的步驟會自己找到答案。'))
    + part('', '一、白話', '用自己的話說：發生了什麼事？')
    + astep(1, 's1', '', '排順序', '白話', '排一排：按下綠旗以後，依序發生什麼事？', 5,
            '把卡片照順序排好，再按「驗證並模擬」。排對了，小跑道會照你的順序跑一次，看看「變數」怎麼變。', order_act())
    + astep(2, 's2', '', '想一想', '白話', '想一想：一直按 z 會怎樣？', 3, '先自己想，再點答案。', Q1 + Q2
            + note('check', '翻譯機的第一條規則', '白話裡出現「<b>記住</b>」→ 程式要用 <b>變數</b>；出現「<b>要…才可以</b>」→ 程式要用 <b>如果</b>。'))
    + part('', '二、翻譯', '翻譯機：把白話翻成程式要知道的事')
    + astep(3, 's3', '', '4個問題', '翻譯', '翻譯機：誰？什麼時候？做什麼？有沒有條件？', 5,
            '每一句白話，都翻成程式要知道的 4 件事。選好以後按「驗證」。', tr_act()
            + note('tip', '為什麼要問這 4 個問題？', '<b>誰</b> → 程式寫在哪個角色身上；<b>什麼時候</b> → 用哪一個黃色帽子積木；<b>做什麼</b> → 下面接什麼積木；<b>有沒有條件</b> → 要不要用「如果」。'))
    + astep(4, 's4', '', '去哪找', '翻譯', '去哪一類找？幫白話配上積木的顏色', 3,
            '每一句白話，點一個積木分類。不確定可以打開下面的「翻譯機對照卡」。', col_act())
    + part('', '三、流程圖', '把翻譯排成流程圖')
    + astep(5, 's5', '', 'z 流程圖', '流程圖', '按 z 的流程圖', 4,
            '把卡片放進流程圖的空格：◇ 要問「輪到左腳了嗎」，「是」的下面放 3 件要做的事。有幾張是<b>陷阱</b>，用不到！', FCZ)
    + astep(6, 's6', '', 'x 流程圖', '流程圖', '換你做：按 x 的流程圖', 4,
            '自己做做看。做完比一比：<b>跟 z 的流程圖，哪幾格不一樣？</b>那就是等一下要改的地方。', FCX)
    + part('b', '四、組積木', '照流程圖組積木（全部寫在「男生」身上）')
    + step(7, 's7', 'b', '① 綠旗', '男生', '① 綠旗：回到起跑位置、記住先跨左腳', 4, '學過的積木',
           ol('看翻譯表第 1 列：<b>誰</b>＝男生，所以先點 <b>男生</b>。',
              f'「按下綠旗的時候」→ 去 {cat("event", "事件")} 找帽子積木。',
              f'「回到起跑位置」→ 去 {cat("motion", "動作")} 找。位置是 <b>x: -202、y: 22</b>（看右邊的座標圖）。',
              f'「記住下一步跨左腳」→ 去 {cat("data", "變數")} 找。<b>男生要按</b> 要設成什麼？',
              f'（加分）說一句加油的話 → {cat("looks", "外觀")}。')
           + tryit('把男生拖到舞台中間，再按<b>綠旗</b> → 男生回到最左邊的起跑位置。'),
           lock('tr', '步驟 3 翻譯機', fig('b1a', 'b', '男生 ①：回到起跑位置、先輪到 Z'))
           + '<figure><div data-fig="xy"></div><figcaption>x 是左右、y 是上下：起跑位置 x -202、y 22</figcaption></figure>'
           + '<figure><div data-fig="stance"></div><figcaption>右腳已經在前面了，下一步跨左腳 → 設 Z</figcaption></figure>')
    + step(8, 's8', 'b', '② 按 z', '男生', '② 照「按 z 的流程圖」組積木', 5, '學過的積木',
           ol(f'流程圖最上面「按下 z 的時候」→ {cat("event", "事件")}。',
              f'◇「輪到左腳了嗎？」→ 去 {cat("control", "控制")} 找「如果 ◇ 那麼」；◇ 裡的「比一比」→ 去 {cat("op", "運算")} 找「＝」，左邊放 {cat("data", "男生要按")}、右邊打 <b>Z</b>。',
              f'「是」下面 3 件事 → 分別去 {cat("motion", "動作")}、{cat("looks", "外觀")}、{cat("data", "變數")} 找，放進「如果」裡面。',
              '「否」什麼都不做 → <b>不用拼</b>！')
           + tryit('按綠旗，按一下 <b>z</b> → 往前一步。<b>再按 z → 不會動</b>，跟你在步驟 2 想的一樣嗎？'),
           lock('fc1', '步驟 5 按 z 的流程圖', fig('bz', 'b', '男生 ②：按 z'))
           + '<figure><div data-fig="turn"></div><figcaption>z＝左腳、x＝右腳：變數「男生要按」記住下一步該哪一隻腳</figcaption></figure>')
    + step(9, 's9', 'b', '③ 按 x', '男生', '③ 照「按 x 的流程圖」組積木', 3, '學過的操作',
           ol('小技巧：在 ② 的帽子積木按右鍵 → <b>複製</b>。', '對照步驟 6：<b>x 的流程圖和 z 的流程圖哪幾格不一樣？</b>就改那幾個地方。')
           + tryit('按綠旗，<b>z、x、z、x</b> 輪流按 → 男生一直往前跑！一直按同一個鍵 → 不會動。'),
           lock('fc2', '步驟 6 按 x 的流程圖', '<figure><div data-fig="diff"></div><figcaption>② 和 ③ 只差這 3 個地方</figcaption></figure>' + fig('bx', 'b', '男生 ③：按 x')))
    + part('', '整合', '對答案、除錯、挑戰、存檔')
    + f"""<section class="step" id="s10" data-t="完整程式" data-g="收尾">
  <div class="shead"><span class="num">10</span><h2>每個角色的完整程式</h2><span class="chip">2 分鐘</span></div>
  <p class="goal">這一節只有 <b>男生</b> 有程式（3 段）。對照你的流程圖：每一格都變成一塊積木了嗎？</p>
  {lock('fc2', '步驟 6 按 x 的流程圖', box('b', [plain('b1a', '男生 ①'), plain('bz', '男生 ②'), plain('bx', '男生 ③')]))}
</section>
<section class="step" id="s11" data-t="除錯" data-g="收尾">
  <div class="shead"><span class="num">11</span><h2>測試與除錯：回去看流程圖</h2><span class="chip">2 分鐘</span></div>
  {dbg([('按 z 完全不會動', '一開始沒有「記住先跨左腳」，或 ＝ 右邊打錯字', '流程圖 ①：男生要按 設為 Z'), ('按一下 z 就不會再動', '按 x 的 ◇ 還是問「＝ Z」', 'x 流程圖的 ◇ 要問 ＝ X'), ('一直按 z 也會跑', '「是」下面少了「記住換右腳」', '加上 男生要按 設為 X'), ('開始時不在最左邊', '定位到 的 x、y 打錯', '定位到 x: -202　y: 22')])}
  <p style="margin-top:8px">☐ 一直按同一個鍵不會跑　☐ 輪流按會跑、腳會動　☐ 再按綠旗回到起跑位置</p>
</section>
<section class="step" id="s12" data-t="挑戰" data-g="收尾">
  <div class="shead"><span class="num">12</span><h2>挑戰：先說白話，再改程式</h2><span class="chip">做完的同學</span></div>
  <div class="cols"><div class="how stack">{ol('白話：「每一步跨更大」→ 要改哪一格？（提示：動作）', '白話：「起跑前喊一句自己的口號」→ 要改哪一格？', '白話：「跑到終點要停下來」→ 翻譯看看：誰？什麼時候？做什麼？（下一節會做）')}</div><div class="fig">{plain('ch1', '挑戰 1 的答案')}</div></div>
</section>
{SAVE(13)}""")

CSS = r"""<style>
:root{--event:#FFBF00;--motion:#4C97FF;--looks:#9966FF;--control:#FFAB19;--op:#59C059;--data:#FF8C1A;--sensing:#5CB1D6;--bad:#C93B30}
.act{border:1px solid var(--line);border-radius:12px;padding:14px;background:var(--panel);margin:10px 0}
.act .lbl{font-size:13px;color:var(--muted);font-weight:700;margin:6px 0}
.tcard{font:inherit;font-size:15px;padding:9px 12px;border-radius:10px;border:2px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer;text-align:left;line-height:1.35}
.tcard:hover{border-color:var(--accent)}
.pool,.bank{display:flex;flex-wrap:wrap;gap:8px;min-height:44px;padding:8px;border-radius:10px;background:var(--fig-bg)}
.slots{list-style:none;counter-reset:s;margin:0;padding:0;display:grid;gap:6px;min-height:44px}
.slots li{counter-increment:s;display:flex;align-items:center;gap:8px}
.slots li::before{content:counter(s);flex:none;width:26px;height:26px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;font-weight:700;font-size:13px}
.slots li .tcard{flex:1}
.tcard.ok,.act select.ok,.qopt.ok,.crow.ok{border-color:var(--ok);background:var(--ok-soft)}
.tcard.bad,.act select.bad,.qopt.bad,.crow.bad{border-color:var(--bad);background:var(--warn-bg)}
.tcard.now{outline:3px solid var(--accent);outline-offset:2px}
.actbar{display:flex;gap:8px;justify-content:flex-end;margin-top:10px;flex-wrap:wrap}.actbar.left{justify-content:flex-start}
.fb{margin-top:8px;font-weight:700;min-height:1.4em}.fb.ok{color:var(--ok)}.fb.bad{color:var(--bad)}
.mini{margin-top:10px;padding:10px;border-radius:10px;background:var(--fig-bg)}
.mtrack{position:relative;height:44px;border-bottom:3px solid #c9b9a8;background:repeating-linear-gradient(90deg,transparent 0 11%,rgba(0,0,0,.06) 11% 11.4%)}
.runner{position:absolute;left:0;bottom:2px;font-size:32px;transform:scaleX(-1);transition:left .35s}
.mfin{position:absolute;right:0;bottom:2px;font-size:28px}
.mrow{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-top:8px;font-size:14px}
.mvar b{display:inline-block;min-width:54px;text-align:center;padding:2px 8px;border-radius:6px;background:var(--data);color:#fff}
.mkey{font-family:var(--f-mono);font-weight:700}
.quiz .qq{font-weight:700;margin-bottom:8px}.qopts{display:flex;flex-wrap:wrap;gap:8px}
.qopt{font:inherit;padding:8px 12px;border-radius:10px;border:2px solid var(--line);background:var(--bg);color:var(--ink);cursor:pointer}
.tablewrap{overflow-x:auto}
.trt{border-collapse:collapse;width:100%;min-width:640px;font-size:14px}
.trt th,.trt td{border:1px solid var(--line);padding:6px;vertical-align:middle}
.trt th{background:var(--fig-bg);font-family:var(--f-display)}
.trt td.say{font-weight:700;min-width:150px}
.act select{font:inherit;font-size:14px;width:100%;padding:6px;border-radius:8px;border:2px solid var(--line);background:var(--bg);color:var(--ink)}
.crow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:6px 8px;border:2px solid transparent;border-radius:10px}
.crow+.crow{margin-top:4px}.crow .say{font-weight:700}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.cchip{font:inherit;font-size:13px;font-weight:700;padding:4px 10px;border-radius:999px;border:2px solid var(--c);background:transparent;color:var(--ink);cursor:pointer}
.cchip.on{background:var(--c);color:#fff}
.hintd,.ansd{margin-top:8px}.hintd summary,.ansd summary{cursor:pointer;font-weight:700;color:var(--accent)}
.chart{display:flex;flex-direction:column;align-items:center;gap:4px;margin-top:12px;padding:12px;border-radius:10px;background:var(--fig-bg)}
.chart .node{padding:9px 16px;border-radius:10px;font-weight:700;text-align:center}
.chart .hat{background:var(--event);color:#3b2a00;border-radius:22px 22px 10px 10px}
.chart .ar{font-weight:700;color:var(--muted)}
.dia{display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 18px;border:2px dashed var(--control);border-radius:28px;background:var(--panel)}
.dl{font-weight:700;font-size:14px}
.branch{display:flex;gap:18px;flex-wrap:wrap;justify-content:center;width:100%}
.yes,.no{display:flex;flex-direction:column;align-items:center;gap:6px;min-width:230px}
.node.none{border:2px solid var(--line);background:var(--panel);font-weight:500}
.slot{min-width:220px;min-height:42px;border:2px dashed var(--muted);border-radius:10px;display:flex;align-items:stretch;justify-content:center;background:var(--panel)}
.slot:empty::after{content:"（空格）";align-self:center;color:var(--muted);font-size:13px}
.slot .tcard{flex:1}
.slot.ok{border-style:solid;border-color:var(--ok)}.slot.bad{border-style:solid;border-color:var(--bad)}
.fc.passed .chart .tcard{border-color:var(--c);box-shadow:inset 8px 0 0 var(--c)}
.fc.passed .chart .tcard::after{content:" → " attr(data-cn);font-size:12px;font-weight:700;color:var(--c)}
.lock .lockmsg{padding:12px;border-radius:10px;border:2px dashed var(--line);background:var(--fig-bg);font-size:14px}
.lock .teach{display:block;margin-top:6px;font:inherit;font-size:12px;background:none;border:0;color:var(--muted);text-decoration:underline;cursor:pointer;padding:0}
.lock:not(.open) .ansd{display:none}.lock.open .lockmsg{display:none}
.lock.open .ansd{display:block}
@media (max-width:640px){.slot{min-width:0;width:100%}.yes,.no{min-width:0;width:100%}}
</style>"""

JS = r"""<script>
/* 思考版互動 v3.0 · 2026-12-16 */
(function(){
  const $$=(s,r=document)=>[...r.querySelectorAll(s)];
  const unlock=k=>{if(!k)return;$$('.lock[data-need="'+k+'"]').forEach(el=>el.classList.add('open'));};
  $$('.lock .teach').forEach(b=>b.addEventListener('click',()=>b.closest('.lock').classList.add('open')));
  const shuffle=box=>{const c=[...box.children];for(let i=c.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[c[i],c[j]]=[c[j],c[i]];}c.forEach(x=>box.appendChild(x));};
  const setFb=(fb,ok,html)=>{fb.className='fb '+(ok?'ok':'bad');fb.innerHTML=html;};
  /* 示範動畫：按綠旗，再自動輪流按 Z、X */
  $$('[data-demo]').forEach(b=>b.addEventListener('click',()=>{
    const st=document.getElementById('stage');st.scrollIntoView({behavior:'smooth',block:'center'});
    document.getElementById('flagBtn').click();
    const K=k=>document.querySelector('.keys [data-k="'+k+'"]');let i=0;
    setTimeout(function t(){if(i>=36)return;(i%2?K('X'):K('Z')).dispatchEvent(new Event('pointerdown'));i++;setTimeout(t,230);},1600);}));
  /* 1 排順序 */
  $$('.act.order').forEach(act=>{
    const pool=act.querySelector('.pool'),slots=act.querySelector('.slots'),fb=act.querySelector('.fb'),ans=act.dataset.ans.split(',');
    const runner=act.querySelector('.runner'),mvar=act.querySelector('.mvar b'),mkey=act.querySelector('.mkey');
    let pos=0,playing=false;
    const mini=()=>{runner.style.left=Math.min(pos*11,86)+'%';};
    const resetMini=()=>{pos=0;mini();mvar.textContent='？';mkey.textContent='';};
    shuffle(pool);
    act.addEventListener('click',e=>{const c=e.target.closest('.tcard');if(!c||playing)return;
      $$('.tcard',act).forEach(x=>x.classList.remove('ok','bad','now'));fb.textContent='';
      if(c.parentElement===pool){const li=document.createElement('li');li.appendChild(c);slots.appendChild(li);}
      else{const li=c.parentElement;pool.appendChild(c);li.remove();}});
    act.querySelector('.redo').addEventListener('click',()=>{if(playing)return;$$('.tcard',slots).forEach(c=>{c.classList.remove('ok','bad','now');pool.appendChild(c);});slots.innerHTML='';fb.textContent='';resetMini();shuffle(pool);});
    act.querySelector('.check').addEventListener('click',()=>{if(playing)return;
      const got=$$('.tcard',slots);
      if(got.length<ans.length){setFb(fb,false,'還有 '+(ans.length-got.length)+' 張卡片沒排進來。');return;}
      let bad=0;got.forEach((c,i)=>{const ok=c.dataset.k===ans[i];c.classList.toggle('ok',ok);c.classList.toggle('bad',!ok);if(!ok)bad++;});
      if(bad){setFb(fb,false,'有 '+bad+' 張放錯了（紅色的）。'+(act.dataset.hint||''));return;}
      setFb(fb,true,'全部正確！看小跑道照你的順序跑一次 ↓');playing=true;resetMini();let i=0;
      (function tick(){if(i>0)got[i-1].classList.remove('now');if(i>=got.length){playing=false;setFb(fb,true,'排對了！這就是男生的程式要做的事。注意看：每跑一步，變數都要「記住」下一步換哪隻腳。');unlock(act.dataset.unlock);return;}
        const c=got[i];c.classList.add('now');const d=c.dataset.do;
        if(d==='flag'){resetMini();mkey.textContent='🟢 綠旗';}
        else if(d==='home'){pos=0;mini();}
        else if(d==='varL')mvar.textContent='左腳 Z';
        else if(d==='varR')mvar.textContent='右腳 X';
        else if(d==='keyz')mkey.textContent='⌨️ 按 z';
        else if(d==='keyx')mkey.textContent='⌨️ 按 x';
        else if(d==='run'){pos++;mini();}
        i++;setTimeout(tick,900);})();
    });
  });
  /* 2 想一想 */
  $$('.act.quiz').forEach(q=>{const fb=q.querySelector('.fb');$$('.qopt',q).forEach(b=>b.addEventListener('click',()=>{
    $$('.qopt',q).forEach(x=>x.classList.remove('ok','bad'));const ok=!!b.dataset.ok;b.classList.add(ok?'ok':'bad');setFb(fb,ok,b.dataset.fb);}));});
  /* 3 翻譯機 */
  $$('.act.tr').forEach(act=>{const fb=act.querySelector('.fb');
    $$('select',act).forEach(s=>s.addEventListener('change',()=>s.classList.remove('ok','bad')));
    act.querySelector('.check').addEventListener('click',()=>{let bad=0,empty=0;
      $$('select',act).forEach(s=>{if(!s.value){empty++;s.classList.remove('ok');s.classList.add('bad');return;}const ok=s.value===s.dataset.a;s.classList.toggle('ok',ok);s.classList.toggle('bad',!ok);if(!ok)bad++;});
      if(empty){setFb(fb,false,'還有 '+empty+' 格沒選。');return;}
      if(bad){setFb(fb,false,'有 '+bad+' 格不對（紅色的）。想一想：按 z 跑完以後，下一步要記住哪一隻腳？要輪到哪一隻腳才可以跑？');return;}
      setFb(fb,true,'翻譯完成！步驟 7 的積木答案打開了。');unlock(act.dataset.unlock);});});
  /* 4 去哪一類找 */
  $$('.act.col').forEach(act=>{const fb=act.querySelector('.fb');
    $$('.crow',act).forEach(r=>$$('.cchip',r).forEach(b=>b.addEventListener('click',()=>{$$('.cchip',r).forEach(x=>x.classList.remove('on'));b.classList.add('on');r.classList.remove('ok','bad');})));
    act.querySelector('.check').addEventListener('click',()=>{let bad=0;
      $$('.crow',act).forEach(r=>{const on=r.querySelector('.cchip.on');const ok=!!on&&on.dataset.c===r.dataset.a;r.classList.toggle('ok',ok);r.classList.toggle('bad',!ok);if(!ok)bad++;});
      if(bad){setFb(fb,false,'有 '+bad+' 句不對（紅色的）。打開下面的對照卡看看。');return;}
      setFb(fb,true,'全部正確！等一下組積木，就照這些顏色去找。');});});
  /* 5、6 流程圖 */
  $$('.act.fc').forEach(act=>{
    const bank=act.querySelector('.bank'),fb=act.querySelector('.fb'),cond=act.dataset.cond,acts=act.dataset.acts.split(',');
    shuffle(bank);
    const clear=()=>{act.classList.remove('passed');$$('.slot',act).forEach(s=>s.classList.remove('ok','bad'));fb.textContent='';};
    act.addEventListener('click',e=>{const c=e.target.closest('.tcard');if(!c)return;clear();
      if(c.parentElement===bank){const slot=$$('.slot[data-type="'+c.dataset.type+'"]',act).find(s=>!s.querySelector('.tcard'));
        if(!slot){setFb(fb,false,c.dataset.type==='cond'?'◇ 只能放一張。先點掉裡面那張，再放新的。':'「是」下面的格子放滿了。先點掉一張，再放新的。');return;}
        slot.appendChild(c);}
      else bank.appendChild(c);});
    act.querySelector('.redo').addEventListener('click',()=>{$$('.slot .tcard',act).forEach(c=>bank.appendChild(c));clear();shuffle(bank);});
    act.querySelector('.check').addEventListener('click',()=>{
      const cs=act.querySelector('.slot[data-type="cond"]'),cc=cs.querySelector('.tcard');
      const as=$$('.slot[data-type="act"]',act),need=acts.slice();let bad=0,empty=0;
      if(!cc){empty++;}else{const ok=cc.dataset.k===cond;cs.classList.toggle('ok',ok);cs.classList.toggle('bad',!ok);if(!ok)bad++;}
      as.forEach(s=>{const c=s.querySelector('.tcard');if(!c){empty++;return;}const j=need.indexOf(c.dataset.k);const ok=j>=0;if(ok)need.splice(j,1);s.classList.toggle('ok',ok);s.classList.toggle('bad',!ok);if(!ok)bad++;});
      if(empty){setFb(fb,false,'還有 '+empty+' 個空格。');return;}
      if(bad){setFb(fb,false,'有 '+bad+' 格不對（紅框）。想一想：◇ 要問輪到哪一隻腳？跑完一步，下一步要記住哪隻腳？');return;}
      act.classList.add('passed');setFb(fb,true,'流程圖正確！每一格旁邊出現了積木分類 → 照這些顏色去找積木。下面的答案也打開了。');unlock(act.dataset.unlock);});
  });
})();
</script>"""

def build():
    M.LESSON_BODY[1] = T1
    html = M.page(1)
    html = html.replace(f'{M.VER} · {M.DATE}', f'{VER} · {DATE}')
    html = html.replace('運動會賽跑 第1節', '運動會賽跑 思考版 第1節')
    html = html.replace('<span class="chip">建議 1 節課</span>', '<span class="chip">建議 1–2 節課</span>')
    s = html.index('<nav class="series"'); e = html.index('</nav>', s)
    html = html[:s] + ('<nav class="series" aria-label="運動會賽跑">'
                       '<a href="sports-think-1.html" class="on">思考版 第1節 男生跑起來（樣本）</a>'
                       '<a href="sports-day.html">原本的第1節（看圖拼積木版）</a>'
                       '<a href="ilc-upload.html" class="ilcpill">⬆ 上傳宜蘭 Scratch</a>') + html[e:]
    html = html.replace('<div class="wrap">', CSS + '\n<div class="wrap">', 1)
    i = html.index('<script src="assets/skills.js">')
    html = html[:i] + JS + '\n' + html[i:]
    open(OUT, 'w', encoding='utf8').write(html)
    print('wrote', OUT)

if __name__ == '__main__':
    build()
