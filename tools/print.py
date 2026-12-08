#!/usr/bin/env python3
"""黑白列印版：deck.html → print.html（每頁一張 A4 橫式，步驟全部展開，連結加上 QR code）。
接著跑 node tools/pdf.cjs 輸出 PDF。"""
import re, io, html, pathlib, os
COLOR = os.environ.get('COLOR') == '1'
import qrcode, qrcode.image.svg as S

root = pathlib.Path(__file__).resolve().parent.parent
deck = (root / 'deck.html').read_text(encoding='utf8')
SITE = 'https://mattsue1003.github.io/miaoli-icope-share/'

head = deck[:deck.index('<header class="bar">')]
SEC = re.compile(r'<section class="slide([^"]*)" data-title="([^"]+)"[^>]*>(.*?)</section>', re.S)

# 頁面上只有文字、沒有超連結的網址，列印版補上 QR
EXTRA = {
 '官方手冊 交給 AI 的三種做法': [('國健署工作手冊', 'https://health99.hpa.gov.tw/health99en/HE/D/12/8715'), ('NotebookLM', 'https://notebooklm.google.com'), ('Gemini', 'https://gemini.google.com'), ('ChatGPT', 'https://chatgpt.com')],
 '資源連結 知識資料夾：手冊加說明檔': [('國健署工作手冊', 'https://health99.hpa.gov.tw/health99en/HE/D/12/8715')],
 'Gemini、ChatGPT、Claude 怎麼選': [('ChatGPT', 'https://chatgpt.com'), ('Gemini', 'https://gemini.google.com'), ('Claude', 'https://claude.ai')],
 '三不原則與去識別化': [('去識別化工作台', 'https://mattsue1003.github.io/ltc-deid-workbench/')],
 '收案 語音輸入：Typeless': [('Typeless', 'https://www.typeless.com/?via=a98a08')],
 '收案 不用安裝：ChatGPT、Gemini 的麥克風': [('ChatGPT', 'https://chatgpt.com'), ('Gemini', 'https://gemini.google.com')],
 '官方手冊 Chrome 問問 Gemini 讀 PDF': [('WHO ICOPE 手冊', 'https://www.who.int/publications/b/71300')],
 '衛教 降低 AI 感：先找參考圖': [('Google 圖片搜尋', 'https://images.google.com'), ('健康九九＋ 衛教素材', 'https://health99.hpa.gov.tw/health99/HealthEducation?siteId=1&nodeId=12'), ('Canva 範本', 'https://www.canva.com/templates/')],
 '衛教 參考設計做簡報': [('Gemini', 'https://gemini.google.com'), ('ChatGPT', 'https://chatgpt.com')],
 '官方手冊 Gemini 筆記本': [('Gemini', 'https://gemini.google.com')],
 '衛教 ChatGPT 參考風格做衛教單張': [('ChatGPT', 'https://chatgpt.com')],
 '衛教 Canva 魔法圖層改字改圖': [('Canva', 'https://www.canva.com')],
 '衛教 免費版：Gemini 建立圖像': [('健康九九＋ 衛教素材', 'https://health99.hpa.gov.tw/health99/HealthEducation?siteId=1&nodeId=12'), ('Gemini', 'https://gemini.google.com')],
 '轉介 Gemini 任務建立轉介資源表': [('Gemini', 'https://gemini.google.com')],
 '資源連結 請 AI 整理在地資源': [('Gemini', 'https://gemini.google.com'), ('ChatGPT', 'https://chatgpt.com')],
}
# 頁面上已經有 QR 圖的網址（不重複放）
HAS_QR = {
 'img/qr-leaflets.svg': 'https://icope-leaflets-tw-2026.tedandet.chatgpt.site',
 'img/qr-mi.svg': 'https://mattsue1003.github.io/motivational-interviewing/',
 'img/qr-handbook.svg': 'https://health99.hpa.gov.tw/health99en/HE/D/12/8715',
 'img/qr-lens.svg': 'https://mattsue1003.github.io/google-lens-guide/',
 'img/qr-resdb.svg': 'https://mattsue1003.github.io/miaoli-icope-share/resources.html',
 'img/qr-qrtool.svg': 'https://mattsue1003.github.io/qr-toolbox/',
}

def qr_svg(url):
    buf = io.BytesIO()
    qrcode.make(url, image_factory=S.SvgPathImage, border=2,
                error_correction=qrcode.constants.ERROR_CORRECT_M).save(buf)
    svg = buf.getvalue().decode()
    return svg[svg.index('<svg'):]

def label(t):
    h = re.search(r'<h3[^>]*>(.*?)</h3>', t, re.S)
    if h: t = h.group(1)
    t = re.sub(r'<div class="k">.*?</div>', '', t, flags=re.S)
    t = re.sub(r'<span class="ext[^>]*>.*?</span>', '', t, flags=re.S)
    t = html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t))).replace('↗', '').strip()
    return t

pages, total_qr = [], 0
secs = list(SEC.finditer(deck))
for i, m in enumerate(secs, 1):
    cls, title, body = m.groups()
    body = body.replace(' loading="lazy"', '')
    skip = {u for k, u in HAS_QR.items() if k in body}
    links, seen = [], set()
    for a in re.finditer(r'<a ([^>]*?)href="([^"#][^"]*)"([^>]*)>(.*?)</a>', body, re.S):
        attrs, href, t = a.group(1) + a.group(3), html.unescape(a.group(2)), a.group(4)
        if 'fbcard' in attrs or 'coverqr' in attrs or href in skip or href in seen:
            continue
        if not href.startswith('http'):
            href = SITE + href
        seen.add(href)
        lab = label(t)
        if lab in ('開啟網站',):
            lab = title.split(' ', 1)[-1]
        links.append((lab, href))
    for lab, href in EXTRA.get(title, []):
        if href not in seen and href not in skip:
            seen.add(href); links.append((lab, href))
    total_qr += len(links)
    qrs = ''.join(f'<div class="pq">{qr_svg(u)}<span>{html.escape(l)}</span></div>' for l, u in links)
    foot = (f'<footer class="pf"><div class="pt"><b>{html.escape(title)}</b>'
            f'<span>苗栗縣衛生局 ICOPE 分享交流會　12/9　鍾孟修 職能治療師</span>'
            f'<em>{i} / {len(secs)}</em></div>'
            f'<div class="pqs{" many" if len(links) > 6 else ""}">{("<i>本頁連結<br>手機相機掃描</i>" + qrs) if qrs else ""}</div></footer>')
    pages.append(f'<div class="page"><section class="slide{cls}" data-title="{title}">{body}</section>{foot}</div>')

CSS = '''
<style>
/* ── 黑白列印版 ── */
:root{--bg:#fff;--paper:#fff;--ink:#000;--muted:#3a3a3a;--line:#9a9a9a;--soft:#f0f0f0;--mag:#000;--blue:#000;--lime:#8a8a8a;--amber:#4a4a4a;--sky:#555;--green:#000;--code:#f6f6f6;--grain:none}
@page{size:1280px 905px;margin:0}
html,body{height:auto;background:#fff!important}
body{margin:0}
img{filter:grayscale(1) contrast(1.05)}
a{color:#000!important}
.confetti,.copy,.hint,.stepbar,.go{display:none!important}
.page{width:1280px;height:905px;break-after:page;break-inside:avoid;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.page .slide{position:relative;inset:auto;display:flex;width:1280px;height:735px;flex:none;overflow:hidden;background:#fff;padding:28px 56px 16px}
.pf{flex:1;display:flex;align-items:center;gap:24px;margin:0 56px 22px;border-top:2px solid #000;padding-top:10px;min-height:0}
.pt{display:flex;flex-direction:column;gap:4px;min-width:150px;flex:1}
.pt b{font-size:17px;line-height:1.3}.pt span{font-size:12px;color:#444}.pt em{font-style:normal;font-family:var(--f-display);font-weight:800;font-size:14px}
.pqs{display:flex;align-items:flex-start;gap:10px;flex:none}
.pqs>i{font-style:normal;font-size:12px;font-weight:700;color:#444;align-self:center;text-align:right;line-height:1.5;margin-right:4px}
.pq{width:124px;display:flex;flex-direction:column;align-items:center;gap:3px;text-align:center}
.pq svg{width:116px;height:116px;display:block}
.pqs.many .pq{width:114px}.pqs.many .pq svg{width:106px;height:106px}.pqs.many{gap:6px}.pqs.many>i{display:none}
.pq span{font-size:11px;line-height:1.25;font-weight:700;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
/* 步驟全部展開 */
.steps{overflow:visible;gap:4px;justify-content:space-between}
.steps>li:first-child,.steps>li:last-child{margin:0}
.steps li{padding:6px 8px;border:0;border-bottom:1px solid #bbb;border-radius:0;cursor:default;background:none!important}
.steps li p{display:block;font-size:14px;line-height:1.5;color:#222}
.steps li b{font-size:16.5px}
.steps li .n{background:#000!important;border-color:#000!important;color:#fff!important}
.shotgrid{flex:1;min-height:0;display:grid;gap:8px}
.shotgrid figure{margin:0;position:relative;border:1px solid #777;border-radius:6px;overflow:hidden;background:#fff;min-height:0}
.shotgrid img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.shotgrid figure b{position:absolute;left:4px;top:4px;z-index:2;width:22px;height:22px;border-radius:50%;background:#000;color:#fff;font-family:var(--f-display);font-size:12px;display:grid;place-items:center}
.stepper .prompt{max-height:none!important;overflow:visible;flex:none}
.prompt{border-color:#777}
.fbbtn,.ext{background:#000!important;color:#fff!important}
.talk h3 i{background:#000!important}
.note,.three .fix,.box.fill,.ai3-today,.flow>div{border:1px solid #999}
.work .ph{border-color:#777}
.cover h1 .en b{color:#000}
.check label{border-color:#777}
.four a,.four>div,.three>div,.box,.talk,.dl{border-color:#777;box-shadow:none}
.four a,.four>div{border-top:8px solid #000}.flow>div{border-top:8px solid #000}
.coverqr,.fbcard{box-shadow:none;border-color:#777}
</style>
'''
JS = '''
<script>
document.querySelectorAll('[data-stepper]').forEach(st=>{
  const lis=[...st.querySelectorAll('.steps li')];
  const fig=st.querySelector('figure.shot');
  const g=document.createElement('div');g.className='shotgrid';
  const seen=new Set();let k=0;
  lis.forEach((li,j)=>{const src=li.dataset.img;if(seen.has(src))return;seen.add(src);k++;
    const f=document.createElement('figure');f.innerHTML='<b>'+(j+1)+'</b><img src="'+src+'" alt="">';g.appendChild(f)});
  const cols=k<=2?k:(k<=4?2:3);g.style.gridTemplateColumns='repeat('+cols+',minmax(0,1fr))';
  g.style.gridAutoRows='minmax(0,1fr)';
  fig.replaceWith(g);
});
addEventListener('load',()=>{document.querySelectorAll('.page .slide').forEach(s=>{
  let z=1;const steps=s.querySelector('.steps');
  while(s.scrollHeight>s.clientHeight+1&&z>0.6){z-=0.03;(steps||s.lastElementChild).style.zoom=z}
  if(s.scrollHeight>s.clientHeight+1)document.title+=' OVERFLOW:'+s.dataset.title;
})});
</script>
'''
if COLOR:
    CSS = re.sub(r':root\{--bg:#fff;[^}]*\}\n', ':root{--bg:#fff;--grain:none}\n', CSS).replace('img{filter:grayscale(1) contrast(1.05)}\n', '').replace('a{color:#000!important}\n', '')
out = ('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">\n'
       + head.replace('</style>', '</style>' + CSS, 1).replace('<title>', '<title>')
       + '\n</head><body>\n' + '\n'.join(pages) + JS + '\n</body></html>')
# CSS 要排在原樣式之後才蓋得過：改成附加在 head 最後
out = out.replace(CSS, '', 1).replace('\n</head>', CSS + '\n</head>', 1)
(root / 'print.html').write_text(out, encoding='utf8')
print(len(pages), 'pages,', total_qr, 'QR codes added')
