#!/usr/bin/env python3
import re, csv, pathlib, collections, unicodedata
BASE = pathlib.Path.home()/"workspace/dimsing-full-songbook"
OUT = BASE/"clean"; OUT.mkdir(exist_ok=True)
HAN = re.compile(r'[\u4e00-\u9fff]')
KANA = re.compile(r'[\u3040-\u30ff]')
HANGUL = re.compile(r'[\uac00-\ud7af]')
CHANNEL = re.compile(r'(環星音樂|環星娛樂|WSM Music|晴天林|SunnyLam|637 TWS|EHPMusic|MusicChannel|K歌王|伴奏達人|Ahbima|Official Channel|官方頻道|官方專屬頻道|VEVO|universalmusichk|warnermusichk|eeg music|英皇娛樂|寰亞音樂|Timeless Music|ROCK RECORDS|福茂唱片|華研國際|Sony Music|NKstudio|HK Music|ChillGOOD|myTV SUPER|J Music|Music Channel|唱片|Media Asia|Sun Entertainment|Neway Star|C90s|ZJSTV|avex|滾石|YOYOROCK|JiaXuan|佳選歌曲|流金粵韻|華星唱片|Capital Artists|博美唱片|太陽娛樂|天碟|環球音樂|華納音樂|索尼音樂)', re.I)
WORSHIP = re.compile(r'(詩歌|敬拜|耶穌|基督|教會|福音|HKACM|基恩|同心圓|玻璃海|聖法蘭西斯|禱文|讚美之泉|角聲使團|原始和聲|Sunset Worship|Worship Nations|HALLELUYA|神學院|民眾安全服務隊|民安隊|公益金|民建聯)')
CHILDREN = re.compile(r'(兒歌|童謠|兒童|幼兒|寶寶歌|nursery|港鐵路線歌|天晴童謠|UNCLE PAUL)', re.I)
JUNK = re.compile(r'(Twitch|直播|FanCam|fancam|頒獎典禮|造星|純享版|天賜的聲音|聲夢傳奇|Chill Club|CHILL CLUB|Music Panda|太極|更年期|白噪音|助眠|卡拉OK|Karaoke|KTV|伴奏|純音樂|導唱|Parody|惡搞|AI Music|AI音樂|串燒|Medley|精選集|全集|TOP10|抖音熱門|舞蹈串燒)', re.I)
ALIASES = {
 'Eason Chan 陳奕迅':'陳奕迅','陳奕迅 Eason Chan':'陳奕迅','Eason陳奕迅':'陳奕迅','Eason Chan':'陳奕迅',
 '側田 Justin Lo':'側田','G.E.M.鄧紫棋':'鄧紫棋','G.E.M. 鄧紫棋':'鄧紫棋','GEM鄧紫棋':'鄧紫棋','G.E.M.':'鄧紫棋',
 '周杰倫 Jay Chou':'周杰倫','Jay Chou':'周杰倫','周杰倫/Jay Chou':'周杰倫',
 '林俊杰':'林俊傑','JJ Lin林俊傑':'林俊傑','孫燕姿 Yanzi Sun':'孫燕姿','Sun Yanzi':'孫燕姿',
 '容祖兒 Joey Yung':'容祖兒','Joey Yung':'容祖兒','張敬軒 Hins Cheung':'張敬軒','Hins Cheung':'張敬軒',
 '張學友 Jacky Cheung':'張學友','Jacky Cheung':'張學友','劉德華 Andy Lau':'劉德華','Andy Lau':'劉德華',
 '黎明 Leon Lai':'黎明','Leon Lai':'黎明','陳慧琳 Kelly Chen':'陳慧琳','Kelly Chen 陳慧琳':'陳慧琳',
 '鄭秀文 Sammi Cheng':'鄭秀文','Sammi Cheng':'鄭秀文','王菲 Faye Wong':'王菲','Faye Wong':'王菲',
 'S.H.E':'SHE','S.H.E.':'SHE','Edan 呂爵安':'呂爵安','Edan Lui 呂爵安':'呂爵安','Keung To 姜濤':'姜濤','姜濤 Keung To':'姜濤',
 'MC 張天賦':'MC張天賦','JACE 陳凱詠':'陳凱詠','Jace Chan 陳凱詠':'陳凱詠','林家謙 Terence Lam':'林家謙',
 '陳柏宇 Jason Chan':'陳柏宇','Jason Chan':'陳柏宇','BEYOND':'Beyond','费玉清':'費玉清','郁可唯':'鬱可唯',
 'Eric周興哲':'周興哲','Rainie Yang':'楊丞琳','田馥甄 Hebe Tien':'田馥甄','Hebe Tien':'田馥甄',
 '韋禮安 Weibird Wei':'韋禮安','李克勤 Hacken Lee':'李克勤','Hacken Lee':'李克勤','Lee, Hacken':'李克勤',
 'Leslie Cheung (張國榮)':'張國榮','Leslie Cheung':'張國榮','梅艷芳 Anita Mui':'梅艷芳','Anita Mui':'梅艷芳',
 'Gigi Leung':'梁詠琪','Panther Chan':'陳蕾','陳蕾Panther Chan':'陳蕾','Janice Vidal 衛蘭':'衛蘭','Janice衛蘭':'衛蘭','衞蘭':'衛蘭',
 '陳小春 Jordan Chan':'陳小春','郭富城 Aaron Kwok':'郭富城','許志安 Andy Hui':'許志安','Andy Hui 許志安':'許志安',
 '古巨基 Leo Ku':'古巨基','Leo Ku':'古巨基','梁漢文 Edmond Leung':'梁漢文','Edmond Leung':'梁漢文',
 '謝安琪 Kay Tse':'謝安琪','Kay Tse':'謝安琪','薛凱琪 Fiona Sit':'薛凱琪','Fiona Sit':'薛凱琪',
 '何韻詩 Denise Ho':'何韻詩','Denise Ho':'何韻詩','林奕匡 Phil Lam':'林奕匡','洪嘉豪 Hung Kaho':'洪嘉豪',
 '陳健安 On Chan':'陳健安','On Chan 陳健安':'陳健安','Jer 柳應廷':'柳應廷','Ian 陳卓賢':'陳卓賢',
 'Anson Lo 盧瀚霆':'盧瀚霆','Anson Kong 江𤒹生':'江𤒹生',
}
CANT = set('陳奕迅 張學友 劉德華 黎明 郭富城 張國榮 梅艷芳 譚詠麟 許冠傑 李克勤 張敬軒 容祖兒 楊千嬅 鄭秀文 陳慧琳 陳慧嫻 林子祥 羅文 甄妮 徐小鳳 汪明荃 鄭少秋 陳百強 關正傑 關淑怡 彭羚 蘇永康 梁漢文 許志安 鄭中基 謝霆鋒 陳小春 鄭伊健 古巨基 梁詠琪 Twins 草蜢 達明一派 Beyond 葉蒨文 林憶蓮 關菊英 呂方 張智霖 吳國敬 側田 謝安琪 薛凱琪 何韻詩 麥浚龍 林家謙 姜濤 MIRROR 陳卓賢 柳應廷 呂爵安 MC張天賦 林峯 吳業坤 洪卓立 關智斌 鍾嘉欣 胡鴻鈞 菊梓喬 谷婭溦 譚嘉儀 吳若希 連詩雅 衛蘭 王菀之 泳兒 馮允謙 陳柏宇 周柏豪 林奕匡 陳凱詠 洪嘉豪 陳蕾 陳健安 盧瀚霆 江𤒹生'.split())
CANT.add('Dear Jane'); CANT.add('RubberBand'); CANT.add('Supper Moment')

def clean_singer(s):
    s = s.strip().strip('|').strip()
    s = re.sub(r'\s*-\s*Topic$', '', s)
    s = re.sub(r'\s*(Official.*|官方.*)$', '', s, flags=re.I)
    s = s.strip(' -·|#@')
    s = re.sub(r'^#', '', s)
    if ' #' in s: s = s.split(' #')[0]
    return ALIASES.get(s, s)

def extract_title(raw, singer):
    t = raw.strip()
    m = re.search(r'《([^》]{1,60})》', t)
    if m and len(t) > len(m.group(0)) + 8:
        return m.group(1).strip()
    t = re.sub(r'【[^】]*】', ' ', t)
    t = re.sub(r'\[[^\]]*\]', ' ', t)
    m = re.match(r'^(.{1,40}?)\s*[-–—]\s*(.+)$', t)
    if m:
        pre, rest = m.group(1).strip(), m.group(2).strip()
        if singer and (pre in singer or singer in pre or clean_singer(pre) == singer):
            t = rest
        elif HAN.search(pre) and len(pre) <= 12 and HAN.search(rest) and not re.search(r'[的之了和與]', pre):
            t = rest
    t = re.sub(r'\s*\(?\b(Official Music Video|Official MV|Official Video|Official Audio|Official Lyric Video|Official Lyrics Video|Lyric Video|Lyrics Video|Music Video|Official Visualizer|Visualizer|MV|HD|4K|1080P)\b\)?\s*$', '', t, flags=re.I)
    t = re.sub(r'\s*[-–]\s*(Official.*|Lyrics.*|歌詞.*|字幕.*|Cantonese Jyutping.*|Jyutping.*)$', '', t, flags=re.I)
    t = re.sub(r'\s+', ' ', t).strip(' -–—|·#')
    t = re.sub(r'^#[^ ]+\s*', '', t)
    return t.strip()

def singer_from_title(raw):
    m = re.match(r'^(.{1,30}?)\s*《', raw)
    if m:
        cand = clean_singer(re.sub(r'【[^】]*】|\[[^\]]*\]', '', m.group(1)).strip())
        if cand and not CHANNEL.search(cand) and len(cand) <= 20:
            return cand
    m = re.match(r'^(.{1,30}?)\s*[-–—]\s*', raw)
    if m:
        cand = clean_singer(m.group(1))
        if cand and HAN.search(cand) and not CHANNEL.search(cand) and len(cand) <= 16 and not re.search(r'[的之了]', cand):
            return cand
    return ''

rows = []; excluded = []
def process(line, lang, source):
    line = line.strip()
    if not line or line.startswith('START ') or line.startswith('END '):
        return
    if '|' not in line:
        excluded.append((line, 'no separator', source)); return
    raw_title, raw_singer = [x.strip() for x in line.rsplit('|', 1)]
    if WORSHIP.search(line):
        excluded.append((line, 'worship/religious/community', source)); return
    if CHILDREN.search(line):
        excluded.append((line, 'children/nursery', source)); return
    if JUNK.search(line):
        excluded.append((line, 'tv-show/live-stream/junk', source)); return
    singer = clean_singer(raw_singer)
    if CHANNEL.search(raw_singer) or CHANNEL.search(singer):
        singer = singer_from_title(raw_title)
    title = extract_title(raw_title, singer)
    if not title:
        excluded.append((line, 'empty title after clean', source)); return
    if KANA.search(title) and len(KANA.findall(title)) > 3 and not HAN.search(title):
        excluded.append((line, 'japanese', source)); return
    if HANGUL.search(title):
        excluded.append((line, 'korean', source)); return
    if not HAN.search(title):
        if not (singer in CANT or HAN.search(singer or '')):
            excluded.append((line, 'non-chinese (no Han title/singer)', source)); return
    if not singer:
        excluded.append((line, 'singer is channel/label, unrecoverable', source)); return
    if CHANNEL.search(singer):
        excluded.append((line, 'singer channel/label', source)); return
    rows.append({'title': title, 'singer': singer, 'lang': lang, 'source': source})

for f in sorted((BASE/'raw').glob('*.txt')):
    lang = 'cantonese' if 'cantonese' in f.name else 'mandarin' if 'mandarin' in f.name else 'unknown'
    for line in f.read_text(encoding='utf-8', errors='ignore').splitlines():
        process(line, lang, f.name)
for f in sorted((BASE/'raw-singers').glob('*.txt')):
    lang = 'cantonese' if f.stem in CANT else 'unknown'
    for line in f.read_text(encoding='utf-8', errors='ignore').splitlines():
        process(line, lang, 'singers/'+f.name)

def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    s = re.sub(r'[\s\-–—_·・,，。!！?？:：;；\'"“”‘’()（）\[\]【】《》<>|/\\]', '', s)
    return s.replace('説', '說').replace('裏', '裡')

FAMOUS = set('Beyond 蔡琴 鄧麗君 張學友 劉德華 陳奕迅 周杰倫 林俊傑 王菲 張國榮 梅艷芳 譚詠麟 許冠傑 李克勤 張敬軒 容祖兒 楊千嬅 鄭秀文 陳慧琳 陳慧嫻 林憶蓮 葉蒨文 羅大佑 李宗盛 周華健 任賢齊 張信哲 齊秦 王傑 童安格 趙傳 費玉清 鳳飛飛 蔡依林 孫燕姿 梁靜茹 五月天 SHE 鄧紫棋 薛之謙'.split())
def base_title(title):
    t = title
    t = re.sub(r'\s*[\(（][^)）]*(Live|live|版|Version|version|Remix|remix|Cover|cover|Acoustic|Demo|demo|伴奏|Karaoke|Official|feat\.|Feat\.)[^)）]*[\)）]\s*$', '', t)
    t = re.sub(r'\s*[-–]\s*(Live|Remix|Cover|Acoustic|Demo).*$', '', t, flags=re.I)
    t = re.sub(r'\s+(Live|Remix|Cover)$', '', t, flags=re.I)
    return t.strip(' -–—|·')
# first collapse exact title+singer, merging langs
best = {}
for r in rows:
    r = dict(r); r['title'] = base_title(r['title'])
    if not r['title']:
        continue
    key = (norm(r['title']), norm(r['singer']))
    if key not in best:
        best[key] = r
    else:
        cur = best[key]
        langs = set(cur['lang'].split('+')) | set(r['lang'].split('+'))
        langs.discard('unknown')
        cur['lang'] = '+'.join(sorted(langs)) if langs else 'unknown'
# then ONE entry per song title per language: prefer famous singer, then singer with most songs, then shortest singer name
singer_freq = collections.Counter(r['singer'] for r in best.values())
by_song = {}
for r in best.values():
    for lang in (r['lang'].split('+') if r['lang'] != 'unknown' else ['unknown']):
        key = (norm(r['title']), lang)
        cand = dict(r); cand['lang'] = lang
        score = (1 if r['singer'] in FAMOUS else 0, singer_freq[r['singer']], -len(r['singer']))
        if key not in by_song or score > by_song[key][0]:
            by_song[key] = (score, cand)
# unknown-lang duplicates of a known-lang song: drop
known_titles = {k[0] for k in by_song if k[1] != 'unknown'}
final = [v[1] for k, v in by_song.items() if not (k[1] == 'unknown' and k[0] in known_titles)]
# merge back both-lang same title+singer for counting
merged = {}
for r in final:
    key = (norm(r['title']), norm(r['singer']))
    if key in merged:
        langs = set(merged[key]['lang'].split('+')) | {r['lang']}
        merged[key]['lang'] = '+'.join(sorted(langs))
    else:
        merged[key] = r
best = merged
clean = sorted(best.values(), key=lambda r: (r['lang'], r['singer'], r['title']))
cant = [r for r in clean if 'cantonese' in r['lang']]
mand = [r for r in clean if 'mandarin' in r['lang']]
unk = [r for r in clean if r['lang'] == 'unknown']
both = [r for r in clean if r['lang'] == 'cantonese+mandarin']

def write_txt(path, data):
    path.write_text('\n'.join(f"{r['title']}|{r['singer']}" for r in data) + '\n', encoding='utf-8')
write_txt(OUT/'cantonese.txt', cant)
write_txt(OUT/'mandarin.txt', mand)
write_txt(OUT/'unknown-lang.txt', unk)
with open(OUT/'all-clean.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['title', 'singer', 'lang', 'source'])
    for r in clean:
        w.writerow([r['title'], r['singer'], r['lang'], r['source']])
with open(OUT/'excluded.txt', 'w', encoding='utf-8') as fh:
    for line, reason, src in excluded:
        fh.write(f"{reason}\t{src}\t{line}\n")
sc = collections.Counter(r['singer'] for r in clean)
stats = {
 'raw_files': len(list((BASE/'raw').glob('*.txt'))),
 'singer_files': len(list((BASE/'raw-singers').glob('*.txt'))),
 'kept_before_dedupe': len(rows), 'excluded': len(excluded),
 'clean_unique': len(clean), 'cantonese_incl_both': len(cant),
 'mandarin_incl_both': len(mand), 'both_lang': len(both),
 'unknown_lang': len(unk), 'distinct_singers': len(sc),
}
(OUT/'stats.txt').write_text('\n'.join(f"{k}={v}" for k, v in stats.items()) + '\n', encoding='utf-8')
print(stats)
print('excluded reasons', collections.Counter(r for _, r, _ in excluded))
print('top singers', sc.most_common(30))
