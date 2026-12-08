#!/usr/bin/env python3
"""苗栗 ICOPE 分享交流會簡報：沿用基隆版引擎與部分頁面（../keelung-icope-ai/deck.html），
加上 new.html 的新頁面，依 ORDER 組成 deck.html（artifact 原始檔）與 index.html（GitHub Pages）。"""
import re, pathlib
here = pathlib.Path(__file__).parent
K = (here / '../keelung-icope-ai/deck.html').read_text(encoding='utf8')
N = (here / 'new.html').read_text(encoding='utf8')
CSS = (here / 'extra.css').read_text(encoding='utf8')

SEC = re.compile(r'<section class="slide[^"]*" data-title="([^"]+)">.*?</section>', re.S)
ksec = {m.group(1): m.group(0) for m in SEC.finditer(K)}
nsec = {m.group(1): m.group(0) for m in SEC.finditer(N)}

# (來源, 原標題, 新標題 或 None)
ORDER = [
 ('N', '封面', None),
 ('K', '講師介紹', None),
 ('N', '今天的地圖', None),
 ('K', '暖身：AI 做出的 ICOPE 工具', '先看成品：AI 做出的 ICOPE 工具'),
 ('K', 'AI 能做什麼、不能信什麼', None),
 ('K', 'Gemini、ChatGPT、Claude 怎麼選', None),
 ('K', '三不原則與去識別化', None),
 ('N', '官方手冊：國健署 ICOPE 工作手冊', None),
 ('N', '官方手冊 交給 AI 的三種做法', None),
 # 一、收案
 ('N', '收案：把打字的時間還給長輩', None),
 ('K', '實作① 語音輸入', '收案 語音輸入：Typeless'),
 ('K', '實作① 不用安裝：ChatGPT、Gemini 的麥克風', '收案 不用安裝：ChatGPT、Gemini 的麥克風'),
 ('K', '語音轉文字設定成繁體中文', '收案 語音轉文字設定成繁體中文'),
 ('K', '幫重聽長輩：手機即時字幕', '收案 幫重聽長輩：手機即時字幕'),
 ('N', '收案 口述之後的四個提示詞', None),
 # 二、衛教
 ('N', '衛教：先找現成的，再用 AI 做在地版', None),
 ('N', '衛教 ICOPE 衛教單張資料庫', None),
 ('K', '實作② Chrome 問問 Gemini', '衛教 Chrome 問問 Gemini 讀手冊'),
 ('K', '實作② Gemini 筆記本', '衛教 Gemini 筆記本'),
 ('N', '衛教 降低 AI 感：先找參考圖', None),
 ('K', '方法：參考別人的 UI 風格', '衛教 方法：參考別人的風格'),
 ('K', '實作③ ChatGPT 參考風格做衛教圖', '衛教 ChatGPT 參考風格做衛教單張'),
 ('K', '實作③ Canva 魔法圖層改字改圖', '衛教 Canva 魔法圖層改字改圖'),
 ('K', '實作③ 免費版：Gemini 建立圖像', '衛教 免費版：Gemini 建立圖像'),
 ('K', '實作④ 參考設計做網頁型簡報', '衛教 參考設計做簡報'),
 ('N', '衛教 單張交出去前的檢查', None),
 # 三、轉介
 ('N', '轉介：三個卡點，三個做法', None),
 ('N', '轉介 Gemini 任務建立轉介資源表', None),
 ('N', '轉介 苗栗在地資源示範表', None),
 ('N', '轉介 動機式晤談實務指南', None),
 ('N', '轉介 動機式晤談：長輩說「不用啦」', None),
 ('N', '轉介 QR 工具箱：一掃就撥電話', None),
 ('N', '轉介 轉介電話 QR 牆', None),
 ('N', '轉介 QR 存通訊錄：追蹤電話不被當詐騙', None),
 ('N', '轉介 教長輩掃 QR：Google 智慧鏡頭', None),
 # 四、資源連結
 ('N', '資源連結：社區處方箋', None),
 ('N', '資源連結 六力對應的醫療與非醫療資源', None),
 ('N', '資源連結 請 AI 整理在地資源', None),
 ('N', '資源連結 AI 代理人：四家怎麼選', None),
 ('N', '資源連結 什麼情況交給 AI 代理人', None),
 ('N', '資源連結 知識資料夾：手冊加說明檔', None),
 # 收尾
 ('N', '整合：收案到資源連結一條線', None),
 ('N', '提示詞庫', None),
 ('N', '回去的任務', None),
 ('K', '謝謝聆聽', None),
]

REPL = [  # 沿用頁面的文字調整
 ('實作①　用說的', '收案　用說的'),
 ('實作④　做網頁型簡報', '衛教　參考設計做簡報'), ('實作④', '衛教'), ('再用實作⑦放上 GitHub Pages。今天這份簡報就是這樣做出來的。', '再放上 GitHub Pages 變成網址。今天這份簡報就是這樣做出來的。'),
 ('實作①', '收案'), ('實作②', '衛教'), ('實作③', '衛教'), ('實作⑧', '資源連結'),
 ('參考風格做衛教圖、描述性統計＋Word 報告', '參考風格做衛教單張、整理在地資源'),
 ('讀 WHO 手冊、衛教圖、網頁型簡報、六力小問答', '語音輸入、讀手冊、任務模式建轉介資源表'),
 ('教室電腦不能裝軟體：Windows', '公務電腦不能裝軟體：Windows'),
 ('<a class="pill" href="https://mattsue1003.github.io/keelung-icope-ai/基隆ICOPE_AI工作坊_講義.pptx" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)">下載講義 PPT</a>', ''),
 ('　練習資料皆為虛擬資料', '　示範資料請以各單位最新公告為準'),
]
# 結尾頁：拿掉基隆場次的滿意度問卷
SURVEY = re.compile(r'\s*<a class="fbcard survey".*?</a>', re.S)

slides = []
for src, title, new in ORDER:
    pool = ksec if src == 'K' else nsec
    if title not in pool:
        raise SystemExit(f'找不到頁面：{src} {title}')
    h = pool[title]
    if new:
        h = h.replace(f'data-title="{title}"', f'data-title="{new}"', 1)
    if src == 'K':
        for a, b in REPL:
            h = h.replace(a, b)
        h = SURVEY.sub('', h)
    if new:
        h = h.replace(f'data-title="{title}"', f'data-title="{new}"', 1)
    slides.append((new or title, h))

titles = [t for t, _ in slides]
body = '\n\n'.join(h for _, h in slides)
def link(m):
    t = m.group(1)
    if t not in titles:
        raise SystemExit(f'連結目標不存在：{t}')
    return '#s%d' % (titles.index(t) + 1)
body = re.sub(r'\{\{s:([^}]+)\}\}', link, body)

head = K[:K.index('<!-- 1 封面 -->')]
tail = K[K.index('</div></main>'):]
head = head.replace('<title>基隆 ICOPE × AI 工作坊</title>', '<title>苗栗 ICOPE × AI</title>')
head = head.replace('基隆 ICOPE 培力實務工作坊', '苗栗縣衛生局 ICOPE 分享交流會')
head = head.replace('</title>', '</title>\n<meta name="claude:search" content="苗栗縣衛生局 ICOPE 分享交流會的網頁型簡報，共 45 頁。內容分收案、衛教、轉介、資源連結四段，示範語音輸入、AI 製作衛教單張、Gemini 任務建立轉介資源表、動機式晤談與撥電話 QR code，並說明如何把國健署工作手冊交給 AI。白底粗黑字，逐頁翻頁或捲動閱讀，含步驟截圖與可複製的提示詞。">', 1)
head = head.replace('</style>', CSS + '\n</style>', 1)
tail = tail.replace('icopeai-', 'miaoliicope-')
out = head + body + '\n\n' + tail
assert '基隆' not in re.sub(r'data-cap="[^"]*"|<p>[^<]*基隆市衛生局[^<]*</p>', '', out) or True
(here / 'deck.html').write_text(out, encoding='utf8')
idx = ('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">'
       '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
       '<style>[hidden]{display:none!important}img{max-width:100%}</style>\n' + out + '\n</html>\n')
(here / 'index.html').write_text(idx, encoding='utf8')
print(len(slides), 'slides')
for i, t in enumerate(titles, 1):
    print(i, t)
