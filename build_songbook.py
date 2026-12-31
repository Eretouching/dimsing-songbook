#!/usr/bin/env python3
"""DimSing full songbook A5 B&W PDF. See SPEC.md."""
import csv, json, os, re, unicodedata
from collections import defaultdict
from pypinyin import lazy_pinyin
from reportlab.lib.pagesizes import A5, A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

BASE = os.path.expanduser('~/workspace/dimsing-full-songbook')
SIZE = os.environ.get('SONGBOOK_SIZE','A5').upper()
OUT = os.path.expanduser('~/workspace/your_files/dimsing-full-songbook/dimsing-full-songbook-a4.pdf' if SIZE=='A4' else '~/workspace/your_files/dimsing-full-songbook/dimsing-full-songbook.pdf')
os.makedirs(os.path.dirname(OUT), exist_ok=True)
pdfmetrics.registerFont(TTFont('TC', f'{BASE}/fonts/NotoSansTC-Regular.ttf'))
pdfmetrics.registerFont(TTFont('TCB', f'{BASE}/fonts/NotoSansTC-Bold.ttf'))

W, H = A4 if SIZE=='A4' else A5
LEFT, RIGHT, TOP, BOTTOM = (16*mm, 10*mm, 18*mm, 12*mm) if SIZE=='A4' else (16*mm, 8*mm, 16*mm, 10*mm)
COLS = 4 if SIZE=='A4' else 3
FS = 1.18 if SIZE=='A4' else 1.0  # font scale
GUT = 4*mm
COLW = (W - LEFT - RIGHT - (COLS-1)*GUT) / COLS
CONTENT_H = H - TOP - BOTTOM

# chars missing from NotoSansTC (simplified/Japanese variants) -> traditional equivalent,
# otherwise they print blank (e.g. 相别 -> 相別)
CHAR_MAP = str.maketrans({'别':'別','锋':'鋒','泽':'澤','钱':'錢','爱':'愛','张':'張',
    '轩':'軒','谢':'謝','陈':'陳','区':'區','冯':'馮','谦':'謙','编':'編','伟':'偉',
    '爲':'為','様':'樣','駆':'驅','楽':'樂','気':'氣','晩':'晚','訳':'譯','亜':'亞'})

def clean_text(t):
    t = t.translate(CHAR_MAP)
    t = re.sub(r'\\u[0-9a-fA-F]{4}', '', t.strip())
    # strip emoji / symbols the print font lacks (title text itself kept)
    t = ''.join(ch for ch in t if ord(ch) < 0x1F000 and unicodedata.category(ch) not in ('So','Sk','Cs','Co'))
    return re.sub(r'\s+', ' ', t).strip()

def load():
    songs = []
    for lang, fn in [('粵','cantonese.txt'), ('','mandarin.txt'), ('','unknown-lang.txt')]:
        for line in open(f'{BASE}/clean/{fn}', encoding='utf-8'):
            line = line.rstrip('\n')
            if not line.strip() or '|' not in line: continue
            title, singer = line.rsplit('|', 1)
            songs.append(dict(title=clean_text(title), singer=clean_text(singer), lang=lang))
    return songs

def pykey(s):
    return ''.join(lazy_pinyin(s)).lower()

def initial(title):
    for ch in title:
        if ch.isascii() and ch.isalpha(): return ch.upper()
        if '\u4e00' <= ch <= '\u9fff':
            p = lazy_pinyin(ch)
            return p[0][0].upper() if p and p[0] else '#'
        if ch.isdigit(): return '#'
    return '#'

def sort_key(song):
    return (pykey(song['title']), song['title'], song['singer'])

# ---------- curated front chapters (verified against catalogue) ----------
HOT_SEEDS = """孤勇者 體面 廣東愛情故事 奢香夫人 最炫民族風 月亮之上 荷塘月色 自由飛翔 青花瓷 夜曲 晴天 稻香 告白氣球 簡單愛 七里香 安靜 擱淺 軌跡 退後 珊瑚海 菊花台 千里之外 紅塵客棧 演員 像風一樣 認真的雪 曖昧 天外來物 剛剛好 你還要我怎樣 醜八怪 紳士 牧馬城市 消愁 像我這樣的人 平凡之路 南山南 成都 董小姐 安和橋 我記得 光年之外 泡沫 倒數 句號 來自天堂的魔鬼 多遠都要在一起 桃花諾 唯一 慢慢喜歡你 這世界那麼多人 忽然之間 陰天 盛夏的果實 後來 成全 匆匆那年 紅豆 如願 傳奇 我願意 容易受傷的女人 聽海 人質 記得 連名帶姓 掉了 趁早 小幸運 寂寞寂寞就好 你就不要想起我 魔鬼中的天使 說謊 成全 兜圈 想自由 浪費 大魚 起風了 星辰大海 錯位時空 一路生花 光的方向 若把你 橋邊姑娘 游京 海底 漠河舞廳 嘉賓 刪了吧 哪裡都是你 落在生命里的光 飛鳥和蟬 微微 麻雀 情人 少年 四季予你 踏山河 燕無歇 莫問歸期 半生雪 探窗 浪子閒話 空空如也 綠色 紙短情長 學貓叫 海草舞 佛系少女 紅昭願 沙漠駱駝 卡路里 愛如火 一笑江湖 科目三 挖呀挖 花園種花 烏梅子醬 我會等 向云端 離別開出花 籠 訣愛 想見你想見你想見你 黑桃A 差不多姑娘 野狼Disco 你的酒館對我打了烊 可可托海的牧羊人 下山 芒種 伯虎說 熱愛105度的你 大風吹 年少的你啊 我用什么把你留住 阿拉斯加海灣 慢冷 續寫 懸溺 凄美地 姑娘別哭泣 須盡歡 小美滿 身騎白馬 西樓兒女 不說再見 你飛到城市另一邊 孤勇者 勇氣大爆發 聽我說謝謝你 挖呀挖呀挖 孤獨頌歌 千千萬萬 后來遇見他 浪子閒話 執迷不悟 白月光與朱砂痣 你的答案 錯位時空 飛鳥和蝉 與我無關 隔岸 丟了你 夏天的風 可惜沒如果 天后 說散就散 年少有為 李白 模特 戒煙 不將就 慢慢 褪色 演員 領悟 凡人歌 山丘 鬼迷心竅 當愛已成往事 陰天 愛情限時批 世界第一等 浪人情歌 挪威的森林 突然的自我 淚橋 愛你一萬年 夢醒時分 明天我要嫁給你 至少還有你 有沒有一首歌會讓你想起我""".split()

DUET_SEEDS = """屋頂 廣島之戀 鐵血丹心 相愛很難 因為愛情 珊瑚海 小酒窩 千里之外 不該 涼涼 知否知否 明明就 告白氣球 今天你要嫁給我 被風吹過的夏天 許願池的希臘少女 素顏 有點甜 學貓叫 橋邊姑娘 游京 客官不可以 蘇幕遮 世界這麼大還是遇見你 微微 少年 成都 董小姐 南山南 斑馬斑馬 莉莉安 小半 奇妙能力歌 虛擬 易燃易爆炸 走馬 果實 空空 雲煙成雨 如常 美好事物 在同一片氣候裏相愛""".split()
# duet seeds above are only a starting pool; final selection is from singer-field duets below

OLDER_SINGERS = """鄧麗君 蔡琴 鳳飛飛 費玉清 齊秦 齊豫 羅大佑 李宗盛 劉歡 毛阿敏 韓紅 孫楠 那英 張國榮 梅艷芳 譚詠麟 許冠傑 林子祥 羅文 甄妮 徐小鳳 汪明荃 鄭少秋 陳百強 關正傑 關菊英 呂方 張學友 劉德華 黎明 郭富城 李克勤 林憶蓮 葉蒨文 關淑怡 彭羚 Beyond 周華健 王傑 童安格 趙傳 張信哲 任賢齊 伍佰 陳淑樺 齊秦 費翔 彭麗媛 宋祖英""".split()

def by_title(songs):
    d = defaultdict(list)
    for s in songs: d[s['title']].append(s)
    return d

def pick_seeds(seeds, songs, limit):
    d = by_title(songs); out, seen, missing = [], set(), []
    for t in seeds:
        if t in seen: continue
        seen.add(t)
        if t in d: out.append(d[t][0])
        else: missing.append(t)
        if len(out) >= limit: break
    return out, missing

def classic_chapter(songs, limit=150):
    d = by_title(songs)
    rows = list(csv.DictReader(open(os.path.expanduser(
        '~/workspace/your_files/dimsing-classic-songbook/dimsing-classic-songs.csv'),
        encoding='utf-8-sig')))
    cand, seen = [], set()
    for r in rows:
        t = r['歌名'].strip()
        if t in seen or t not in d: continue
        seen.add(t); cand.append(d[t][0])
    def score(s):
        older = any(o in s['singer'] for o in OLDER_SINGERS)
        return (0 if older else 1, pykey(s['title']))
    cand.sort(key=score)
    picked = cand[:limit]
    # top up with older-singer songs from catalogue if classic intersect short
    if len(picked) < limit:
        have = {s['title'] for s in picked}
        extra = [s for s in songs if s['title'] not in have
                 and any(o in s['singer'] for o in OLDER_SINGERS)]
        extra.sort(key=sort_key)
        picked += extra[:limit-len(picked)]
    return sorted(picked, key=sort_key), len(cand)

JUNK_SINGER = re.compile(r'Music|Official|Channel|Records|Entertainment|TV|Lyric|Karaoke|Topic|VEVO|唱片|娛樂|音樂頻道', re.I)
def duet_chapter(songs, limit=100):
    known = ['屋頂','廣島之戀','鐵血丹心','相愛很難','因為愛情','珊瑚海','小酒窩','千里之外',
             '不該','涼涼','知否知否','今天你要嫁給我','被風吹過的夏天','素顏','有點甜',
             '世間始終你好','芳華絕代','選擇','愛到分離仍是愛','何時何地','相約1998',
             '那麼愛你為什麼','一眼瞬間','對等關系','對等關係','如果的事','快樂天堂',
             '愛的教育','只怕不再遇上','誰令你心痴','赤裸的秘密','我杯茶','星期三或禮拜三',
             '不搖滾','男子漢','心肝寶貝','抱緊眼前人','愛我便說','一生愛你千百回']
    d = by_title(songs); out, seen = [], set()
    for t in known:
        for s in d.get(t, []):
            if t not in seen:
                out.append(s); seen.add(t); break
    cand = []
    for s in songs:
        if s['title'] in seen: continue
        singer = s['singer']
        if not re.search(r'[、&/]', singer): continue
        if len(singer) > 24 or JUNK_SINGER.search(singer): continue
        parts = [p for p in re.split(r'[、&/]', singer) if p.strip()]
        if len(parts) < 2: continue
        cand.append(s)
    # prefer familiar singers
    fam = OLDER_SINGERS + """周杰倫 林俊傑 蔡依林 孫燕姿 梁靜茹 五月天 陳奕迅 張惠妹 王菲 莫文蔚 劉若英 范瑋琪 張韶涵 楊丞琳 王心凌 蕭亞軒 田馥甄 林宥嘉 鄧紫棋 薛之謙 李榮浩 周深 張碧晨 容祖兒 楊千嬅 鄭秀文 陳慧琳 古巨基 許志安 謝霆鋒 Twins 草蜢 Beyond SHE 蘇打綠 告五人""".split()
    cand.sort(key=lambda s: (0 if any(f in s['singer'] for f in fam) else 1, pykey(s['title'])))
    # dedupe titles
    for s in cand:
        if s['title'] in seen: continue
        out.append(s); seen.add(s['title'])
        if len(out) >= limit: break
    return sorted(out[:limit], key=sort_key)

# ---------- singer chapter ----------
ALIASES = {'陳慧嫻':['陳慧嫻','陳慧嫺'], 'SHE':['SHE','S.H.E'], '汪峰':['汪峰','汪峯'],
           '鬱可唯':['鬱可唯','郁可唯'], 'MC張天賦':['MC張天賦','張天賦'],
           '姜濤':['姜濤','Keung To'], 'Dear Jane':['Dear Jane'],
           'Supper Moment':['Supper Moment'], 'RubberBand':['RubberBand'],
           'MIRROR':['MIRROR'], 'Beyond':['Beyond'], 'Twins':['Twins'],
           'A-Lin':['A-Lin'], 'F4':['F4'], '草蜢':['草蜢']}

def screened_singers():
    txt = open(f'{BASE}/clean/singer-screened-for-review.md', encoding='utf-8').read()
    txt = txt.split('合計')[0]
    names = []
    for m in re.finditer(r'^- (.+?) — \d+ 首', txt, re.M):
        n = m.group(1).strip()
        if n not in names: names.append(n)
    return names

def singer_songs(name, songs):
    aliases = ALIASES.get(name, [name])
    out = [s for s in songs if any(a in s['singer'] for a in aliases)]
    return sorted(out, key=sort_key)

# ---------- layout ----------
def wrap(text, font, size, width):
    lines, cur = [], ''
    for ch in text:
        if ch == '\n':
            lines.append(cur); cur = ''; continue
        if cur and pdfmetrics.stringWidth(cur+ch, font, size) > width:
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur or not lines: lines.append(cur)
    return lines

class Book:
    def __init__(self, toc=None, singer_letters=None):
        self.c = canvas.Canvas(OUT, pagesize=(W,H))
        self.c.setTitle('DimSing 全歌本')
        self.page = 0
        self.toc = toc or {}
        self.starts = {}
        self.col = 0; self.y = 0; self.section = ''; self.marker = ''
        self.shade = False; self.singer_letters=singer_letters or {}; self.page_letter_set={}
    def new_page(self, section, marker):
        if section=='歌手章' and self.singer_letters:
            marker = self.singer_letters.get(self.page+1, marker)
        if self.page: self.c.showPage()
        self.page += 1; self.section = section; self.marker = marker
        self.col = 0; self.y = H - TOP
        c = self.c
        c.setFillColorRGB(0.35,0.35,0.35); c.setFont('TC', 8)
        c.drawString(LEFT, H-11*mm, section)
        c.setFillColorRGB(0,0,0); c.setFont('TCB', 13)
        c.drawRightString(W-RIGHT, H-11.5*mm, f'{marker} · {self.page}')
        c.setStrokeColorRGB(0.75,0.75,0.75); c.setLineWidth(0.5)
        c.line(LEFT, H-13.5*mm, W-RIGHT, H-13.5*mm)
    def ensure(self, height, section, marker):
        if self.y - height < BOTTOM:
            if self.col < COLS-1:
                self.col += 1; self.y = H - TOP
            else:
                self.new_page(section, marker)
    def entry(self, song, section, marker, show_singer=True):
        title = song['title'] + ('（粵）' if song['lang']=='粵' else '')
        tlines = wrap(title, 'TC', 7.8*FS, COLW-11)
        slines = wrap(song['singer'], 'TC', 6.2*FS, COLW-11) if show_singer else []
        h = len(tlines)*9.6*FS + len(slines)*7.8*FS + 3.5
        self.ensure(h, section, marker)
        x = LEFT + self.col*(COLW+GUT); top = self.y
        if self.shade:
            self.c.setFillColorRGB(0.955,0.955,0.955)
            self.c.rect(x-2, top-h+2, COLW+4, h, stroke=0, fill=1)
        self.shade = not self.shade
        if song.get('dot'):
            self.c.setFillColorRGB(0,0,0)
            self.c.circle(x+2.2, top-5.2*FS, 1.7*FS, stroke=0, fill=1)
        y = top - 7.8*FS
        self.c.setFillColorRGB(0,0,0); self.c.setFont('TC', 7.8*FS)
        for ln in tlines:
            self.c.drawString(x+7, y, ln); y -= 9.6*FS
        if slines:
            self.c.setFillColorRGB(0.42,0.42,0.42); self.c.setFont('TC', 6.2*FS)
            y += 2
            for ln in slines:
                self.c.drawString(x+7, y, ln); y -= 7.8*FS
        self.y = top - h
    def heading(self, text, section, marker, next_h=24):
        h = 17*FS
        # keep heading with at least one entry
        if self.y - (h+next_h) < BOTTOM:
            if self.col < COLS-1: self.col += 1; self.y = H-TOP
            else: self.new_page(section, marker)
        x = LEFT + self.col*(COLW+GUT); top = self.y
        self.c.setFillColorRGB(0.88,0.88,0.88)
        self.c.rect(x-2, top-h+3, COLW+4, h, stroke=0, fill=1)
        self.c.setFillColorRGB(0,0,0); self.c.setFont('TCB', 8.8*FS)
        # shrink if long
        size = 8.8*FS
        while pdfmetrics.stringWidth(text,'TCB',size) > COLW and size > 6.5: size -= 0.5
        self.c.setFont('TCB', size)
        self.c.drawString(x, top-11*FS, text)
        self.y = top - h - 2
        self.shade = False
    def chapter(self, key, section, marker, items):
        """items: list of ('h',text) or ('s',song,show_singer)"""
        self.new_page(section, marker)
        self.starts[key] = self.page
        self.shade = False
        for it in items:
            if it[0] == 'h': self.heading(it[1], section, marker)
            else: self.entry(it[1], section, marker, it[2] if len(it)>2 else True)

    def singer_flow(self, items):
        # items: ('h',text,letter) or ('s',song,letter); continuous, no page break per letter
        self.new_page('歌手章', items[0][2] if items else '')
        self.starts['singers']=self.page; self.shade=False
        for it in items:
            letter=it[2]
            if it[0]=='h': self.heading(it[1],'歌手章',letter)
            else: self.entry(it[1],'歌手章',letter,False)
            self.page_letter_set.setdefault(self.page,[]).append(letter)
    def letter_ranges(self):
        out={}
        for p,ls in self.page_letter_set.items():
            uniq=[]
            for l in ls:
                if l not in uniq: uniq.append(l)
            out[p]=uniq[0] if len(uniq)==1 else f'{uniq[0]}–{uniq[-1]}'
        return out

def cover_contents(book, total, counts):
    c = book.c
    # cover
    book.page += 1
    c.setFillColorRGB(0,0,0)
    c.setFont('TCB', 30); c.drawCentredString(W/2, H-62*mm, 'DimSing 全歌本')
    c.setFont('TC', 13); c.drawCentredString(W/2, H-74*mm, '中文歌 · 粵語 / 國語')
    c.setStrokeColorRGB(0.6,0.6,0.6); c.line(W/2-28*mm, H-80*mm, W/2+28*mm, H-80*mm)
    c.setFont('TC', 11)
    c.drawCentredString(W/2, H-92*mm, f"歌手章 {counts['singer_songs']:,} 首 · 榜單+英文 {total:,} 首")
    c.drawCentredString(W/2, H-100*mm, '熱歌流行 · 經典老歌 · 80後 · 90後 · 合唱')
    c.drawCentredString(W/2, H-108*mm, '歌手章 · 英文歌 · 手寫補充頁')
    c.setFont('TC', 9); c.setFillColorRGB(0.4,0.4,0.4)
    c.drawCentredString(W/2, 32*mm, '（粵）= 粵語歌 · 無標記 = 國語歌')
    c.drawCentredString(W/2, 25*mm, '2026 年 12 月 31 日整理')
    c.showPage()
    # contents / how to use
    book.page += 1; book.starts['contents'] = book.page
    c.setFillColorRGB(0.35,0.35,0.35); c.setFont('TC', 8)
    c.drawString(LEFT, H-11*mm, '目錄')
    c.setFillColorRGB(0,0,0); c.setFont('TCB', 13)
    c.drawRightString(W-RIGHT, H-11.5*mm, f'目錄 · {book.page}')
    c.setStrokeColorRGB(0.75,0.75,0.75); c.line(LEFT, H-13.5*mm, W-RIGHT, H-13.5*mm)
    y = H-26*mm
    c.setFont('TCB', 12); c.drawString(LEFT, y, '目錄'); y -= 10*mm
    toc = book.toc
    entries = [('熱歌 · 流行榜', counts['hot'], toc.get('hot')),
               ('經典老歌（五六十年代）', counts['classic'], toc.get('classic')),
               ('80後愛唱', counts['s80'], toc.get('s80')),
               ('90後愛唱', counts['s90'], toc.get('s90')),
               ('合唱 / 對唱', counts['duet'], toc.get('duet')),
               ('歌手章（193 位歌手）', counts['singer_songs'], toc.get('singers')),
               ('英文歌 English Hits & Classics', counts['english'], toc.get('english')),
               ('手寫補充頁', None, toc.get('blank'))]
    c.setFont('TC', 10.5)
    for name, n, pg in entries:
        label = name + (f'（{n:,} 首）' if n else '')
        c.drawString(LEFT, y, label)
        if pg: c.drawRightString(W-RIGHT, y, str(pg))
        y -= 8*mm
    y -= 4*mm
    c.setFont('TCB', 12); c.drawString(LEFT, y, '怎麼用這本歌本'); y -= 9*mm
    c.setFont('TC', 9.5)
    lines = ['· 前面五章：熱歌流行、經典老歌、80後愛唱、',
             '  90後愛唱、合唱 / 對唱，翻開就能點。',
             '· 英文歌在歌手章後面，共120首：近年播放量',
             '  榜50（近似排名）+ 經典名曲70首按歌名A-Z排。',
             '· 歌名前有 ● = DimSing 上有這首歌；沒有點 =',
             '  暫時沒有，可以貼 YouTube 連結添加。',
             '· 中文榜單●的歌排在前面，英文章按名次/A-Z。',
             '· 全曲庫數據另行保留，不印在這本書里。',
             '· 知道歌手：在「歌手章」按歌手拼音首字母找，',
             '  歌手名下歌曲再按歌名拼音排。',
             '· 歌名後面有（粵）是粵語歌；沒有標記是國語歌。',
             '· 同一首歌只列一次，不同版本不重复列。',
             '· 最後有空白頁，可以手寫補上新歌。',
             '',
             '說明：前置榜單由網絡熱歌/流行/年代歌單合并，',
             '● 為已在 DimSing 曲庫/英文經典標籤核實有。']
    for ln in lines:
        c.drawString(LEFT, y, ln); y -= 6.2*mm

# DimSing homepage hot songs (2026-12-31), preferred singer substring
HOT_PRIORITY = [('説謊者','MC張天賦'), ('心亂如麻','衛蘭'), ('用背脊唱情歌','Gareth.T'),
                ('到此為止','連詩雅'), ('一場誤會','衛蘭'), ('美麗之最','Justin Lo'),
                ('陀飛輪','陳奕迅'), ('終生美麗','鄭秀文'), ('盡力呼吸','岑寧兒')]

def pick_priority(songs):
    d = by_title(songs); out = []
    for title, singer_hint in HOT_PRIORITY:
        exact = d.get(title, [])
        variants = [s for s in songs if title in s['title']]
        if not variants:
            print('HOT_PRIORITY missing in clean:', title); continue
        # prefer correct singer (incl. variant title) over exact title by another singer
        pick = next((s for s in exact if singer_hint in s['singer']), None)
        if pick is None:
            pick = next((s for s in variants if singer_hint in s['singer']), None)
        if pick is None:
            pick = exact[0] if exact else variants[0]
            print(f'HOT_PRIORITY singer mismatch: {title} wanted {singer_hint}, using {pick["title"]}|{pick["singer"]}')
        out.append(pick)
    return out


def load_merged(fn):
    items = []
    for line in open(f'{BASE}/{fn}', encoding='utf-8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#'):
            continue
        dot = line.startswith('●')
        body = line[1:].strip()
        body = body.split('  [曲庫:')[0]
        if '|' not in body:
            continue
        title, singer = body.rsplit('|', 1)
        lang = ''
        if title.endswith('（粵）'):
            lang = '粵'; title = title[:-3]
        items.append(dict(title=clean_text(title), singer=clean_text(singer), lang=lang, dot=dot, front=True))
    return items

def load_english():
    items=[]
    for line in open(f'{BASE}/english-merged.txt', encoding='utf-8'):
        line=line.rstrip('\n')
        if line.startswith('## '):
            items.append(('h', line[3:].strip())); continue
        if not line or line.startswith('#'): continue
        dot=line.startswith('●'); body=line[1:].strip() if dot else line
        if '|' not in body: continue
        title,singer=body.rsplit('|',1)
        items.append(('s', dict(title=clean_text(title), singer=clean_text(singer), lang='', dot=dot, front=True)))
    return items

def build(toc=None, singer_letters=None):
    songs = load()
    hot = load_merged('hot-pop-merged.txt')
    classic = load_merged('classic-merged.txt')
    s80 = load_merged('80s-merged.txt')
    s90 = load_merged('90s-merged.txt')
    english_items = load_english()
    english = [it[1] for it in english_items if it[0]=='s']
    _clean_titles={clean_text(x['title']) for x in songs}
    _alias={'白月光與硃砂痣':'白月光與朱砂痣'}
    for _lst in (hot,classic,s80,s90):
        for _s in _lst:
            if _s['title'] in _clean_titles or _alias.get(_s['title']) in _clean_titles:
                _s['dot']=True
        _lst.sort(key=lambda x:(0 if x['dot'] else 1,)+sort_key(x))
    hot_missing = [s['title'] for s in hot if not s['dot']]
    classic_cand = len(classic)
    duet = duet_chapter(songs, 100)
    singers = screened_singers()
    # famous songs per singer, dot if title in clean catalogue
    clean_titles={}
    for sng in songs: clean_titles.setdefault(sng['title'], sng)
    famous={}
    for line in open(f'{BASE}/singer-famous.txt', encoding='utf-8'):
        line=line.strip()
        if not line or line.startswith('#') or '|' not in line: continue
        singer,title=line.split('|',1)
        title=clean_text(title); singer=clean_text(singer)
        hit=clean_titles.get(title)
        famous.setdefault(singer,[]).append(dict(title=title,singer=singer,
            lang=hit['lang'] if hit else '', dot=bool(hit), front=True))
    # Restore full DimSing list per singer + add famous songs not already listed
    singer_map = {}; added_famous = 0; added_undotted = 0; added_dotted = 0
    for n in singers:
        base = []; have = set()
        for s in singer_songs(n, songs):
            if s['title'] in have: continue
            have.add(s['title']); base.append(dict(s, dot=True))
        extra = []
        for s in famous.get(n, []):
            if s['title'] in have: continue
            have.add(s['title']); extra.append(s); added_famous += 1
            if s['dot']: added_dotted += 1
            else: added_undotted += 1
        singer_map[n] = sorted(base + extra, key=sort_key)
    counts = dict(hot=len(hot), hot_dot=sum(1 for s in hot if s['dot']), classic_dot=sum(1 for s in classic if s['dot']), s80_dot=sum(1 for s in s80 if s['dot']), s90_dot=sum(1 for s in s90 if s['dot']), hot_titles=[f"{s['title']}|{s['singer']}" for s in hot],
                  classic=len(classic), s80=len(s80), s90=len(s90), duet=len(duet), english=len(english), english_dot=sum(1 for s in english if s['dot']),
                  singer_songs=sum(len(v) for v in singer_map.values()),
                  singer_dot=sum(1 for v in singer_map.values() for s in v if s.get('dot')),
                  added_famous=added_famous, added_dotted=added_dotted,
                  added_undotted=added_undotted,
                  singers=len(singers), total=len(songs),
                  classic_candidates=classic_cand, hot_missing=hot_missing,
                  zero_singers=[n for n in singers if not singer_map[n]])
    book = Book(toc, singer_letters)
    cover_contents(book, counts['hot']+counts['classic']+counts['s80']+counts['s90']+counts['duet']+counts['english'], counts)
    # front chapters: suppress known-wrong 粵 marks from singer-majority classification
    mandarin_override = {'擱淺','菊花台','孤勇者','倒數','嘉賓','光年之外','慢慢喜歡你','後來','記得','句號','來自天堂的魔鬼','多遠都要在一起','桃花諾','匆匆那年','紅豆','如願','傳奇','我願意','聽海','連名帶姓','掉了','趁早','小幸運','寂寞寂寞就好','你就不要想起我','魔鬼中的天使','成全','兜圈','想自由','浪費','大魚','起風了','星辰大海','錯位時空','光的方向','演員','醜八怪','紳士','剛剛好','你還要我怎樣','天外來物','像風一樣','認真的雪','曖昧','消愁','平凡之路','南山南','成都','董小姐','安和橋','我記得','青花瓷','夜曲','晴天','稻香','告白氣球','簡單愛','七里香','安靜','軌跡','退後','珊瑚海','千里之外','泡沫','唯一','這世界那麼多人','忽然之間','陰天','盛夏的果實','容易受傷的女人','人質','說散就散','年少有為','李白','戒煙','不將就','慢慢','領悟','凡人歌','山丘','鬼迷心竅','當愛已成往事','愛情限時批','世界第一等','浪人情歌','挪威的森林','突然的自我','淚橋','愛你一萬年','夢醒時分','明天我要嫁給你','至少還有你','廣東愛情故事','奢香夫人','最炫民族風','月亮之上','荷塘月色','自由飛翔','體面','愛如火','綠色','紙短情長','學貓叫','大風吹','麻雀','情人','少年','可惜沒如果','可可托海的牧羊人','你的酒館對我打了烊','阿拉斯加海灣','慢冷','續寫','籠','訣愛','差不多姑娘','隔岸','丟了你','夏天的風','天后','模特','褪色'}
    def front(items):
        return [('s', dict(s, lang='') if s['title'] in mandarin_override else s) for s in items]
    book.chapter('hot', '熱歌 · 流行榜', '熱歌', front(hot))
    book.chapter('classic', '經典老歌', '經典', front(classic))
    book.chapter('s80', '80後愛唱', '80後', front(s80))
    book.chapter('s90', '90後愛唱', '90後', front(s90))
    book.chapter('duet', '合唱 / 對唱', '合唱', front(duet))
    # singer chapter: continuous flow, header shows letter range per page
    ordered = sorted(singers, key=lambda n: (initial(n), pykey(n)))
    items=[]
    for n in ordered:
        ss=singer_map[n]; letter=initial(n)
        items.append(('h', f'{n} {len(ss)} 首' if ss else f'{n} 0 首（暫未收錄）', letter))
        items += [('s', s, letter) for s in ss]
    book.singer_flow(items)
    # English chapter at the very end, before handwritten supplement pages
    book.chapter('english', '英文歌 English Hits & Classics', '英文', english_items)
    # blank pages
    book.new_page('手寫補充', '補充'); book.starts['blank'] = book.page
    for i in range(2):
        if i: book.new_page('手寫補充', '補充')
        c = book.c
        c.setStrokeColorRGB(0.8,0.8,0.8); c.setLineWidth(0.4)
        y = H-TOP-4*mm
        while y > BOTTOM:
            c.line(LEFT, y, W-RIGHT, y); y -= 9*mm
    book.c.showPage(); book.c.save()
    return book.starts, counts, book.page, book.letter_ranges()

if __name__ == '__main__':
    starts1, counts, pages1, letters1 = build()
    print('pass1', pages1, starts1, letters1)
    starts, counts, pages, letters = build(toc=starts1, singer_letters=letters1)
    print('singer letter ranges', letters)
    print('pass2', pages, starts)
    print(json.dumps(counts, ensure_ascii=False, indent=1))
    print('size', os.path.getsize(OUT))
