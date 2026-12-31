#!/usr/bin/env python3
import re, sys, pathlib, collections, unicodedata, shutil, datetime
BASE = pathlib.Path.home()/"workspace/dimsing-full-songbook"
APPLY = '--apply' in sys.argv
HAN = re.compile(r'[\u4e00-\u9fff]')
KANA = re.compile(r'[\u3040-\u30ff]'); HANGUL = re.compile(r'[\uac00-\ud7af]')
CHANNEL = re.compile(r'(環星|WSM|晴天林|SunnyLam|EHPMusic|MusicChannel|K歌王|伴奏達人|Ahbima|Official Channel|官方|VEVO|universalmusichk|warnermusichk|eeg music|英皇娛樂|寰亞|Timeless Music|ROCK RECORDS|福茂|華研|Sony Music|NKstudio|HK Music|ChillGOOD|myTV|J Music|Music Channel|唱片|Media Asia|Sun Entertainment|Neway|C90s|ZJSTV|avex|滾石|YOYOROCK|JiaXuan|佳選|流金粵韻|華星|Capital Artists|博美|太陽娛樂|天碟|環球音樂|華納音樂|索尼|太合音樂|傑威爾|相信音樂|BinMusic|GM Lyric|Karaoke|CantoKaraoke|VocoMaster|Studio|Channel|Records|Entertainment|TVB|ViuTV|Netflix)', re.I)
JUNK = re.compile(r'(Twitch|直播|FanCam|頒獎|造星|純享版|天賜的聲音|聲夢|Chill Club|CHILL CLUB|Music Panda|白噪音|助眠|卡拉OK|Karaoke|KTV|伴奏|純音樂|導唱|Parody|惡搞|AI Music|串燒|Medley|精選集|全集|TOP10|抖音|舞蹈串燒|歌詞版|Jyutping|粵拼|字幕版|動態歌詞|Lyrics Video|Lyric Video|翻唱|Cover|原曲[:：]|原唱[:：]|演唱會|Concert|Live Video|現場版|詩歌|敬拜|耶穌|基督|教會|福音|兒歌|童謠|兒童|寶寶歌|nursery|消音|MMO|女key|男key|Remaster|修復版|無損|FLAC|FANCAM|自製MV|高清音|黑膠|OST|主題曲$|官方完整版|TOUR|歌詞（|^Lyrics$|CHN/ENG)', re.I)
ALIASES = {'Eason Chan 陳奕迅':'陳奕迅','陳奕迅 Eason Chan':'陳奕迅','Eason Chan':'陳奕迅','Jay Chou 周杰倫':'周杰倫','周杰倫 Jay Chou':'周杰倫','Jay Chou':'周杰倫','周杰倫/Jay Chou':'周杰倫','Jay周杰倫':'周杰倫','周杰倫 (Jay Chou)':'周杰倫','周杰倫 - Jay Chou':'周杰倫','林俊杰':'林俊傑','JJ Lin林俊傑':'林俊傑','JJ Lin 林俊傑':'林俊傑','JJ林俊傑':'林俊傑','JJ Lin (林俊傑)':'林俊傑','JJ Lin':'林俊傑','側田 Justin Lo':'側田','G.E.M.鄧紫棋':'鄧紫棋','G.E.M. 鄧紫棋':'鄧紫棋','容祖兒 Joey Yung':'容祖兒','Joey Yung':'容祖兒','張敬軒 Hins Cheung':'張敬軒','Hins Cheung':'張敬軒','張學友 Jacky Cheung':'張學友','劉德華 Andy Lau':'劉德華','黎明 Leon Lai':'黎明','鄭秀文 Sammi Cheng':'鄭秀文','Sammi Cheng':'鄭秀文','王菲 Faye Wong':'王菲','Faye Wong':'王菲','S.H.E':'SHE','Edan 呂爵安':'呂爵安','Edan Lui 呂爵安':'呂爵安','Keung To 姜濤':'姜濤','MC 張天賦':'MC張天賦','JACE 陳凱詠':'陳凱詠','Jace Chan 陳凱詠':'陳凱詠','林家謙 Terence Lam':'林家謙','陳柏宇 Jason Chan':'陳柏宇','Jason Chan':'陳柏宇','BEYOND':'Beyond','费玉清':'費玉清','郁可唯':'鬱可唯','Eric周興哲':'周興哲','周興哲 Eric Chou':'周興哲','Rainie Yang':'楊丞琳','田馥甄 Hebe Tien':'田馥甄','李克勤 Hacken Lee':'李克勤','Hacken Lee':'李克勤','Leslie Cheung':'張國榮','梅艷芳 Anita Mui':'梅艷芳','Anita Mui':'梅艷芳','Gigi Leung':'梁詠琪','陳蕾Panther Chan':'陳蕾','Janice Vidal':'衛蘭','衞蘭':'衛蘭','陳小春 Jordan Chan':'陳小春','郭富城 Aaron Kwok':'郭富城','許志安 Andy Hui':'許志安','古巨基 Leo Ku':'古巨基','Leo Ku':'古巨基','梁漢文 Edmond Leung':'梁漢文','謝安琪 Kay Tse':'謝安琪','Kay Tse':'謝安琪','薛凱琪 Fiona Sit':'薛凱琪','Fiona Sit薛凱琪':'薛凱琪','何韻詩 Denise Ho':'何韻詩','Denise Ho':'何韻詩','林奕匡 Phil Lam':'林奕匡','洪嘉豪 Hung Kaho':'洪嘉豪','陳健安 On Chan':'陳健安','On Chan 陳健安':'陳健安','Jer 柳應廷':'柳應廷','Ian 陳卓賢':'陳卓賢','Anson Lo 盧瀚霆':'盧瀚霆','Jay Fung 馮允謙':'馮允謙','馮允謙 Jay Fung':'馮允謙','冯允谦':'馮允謙','陳慧嫺':'陳慧嫻','JOLIN 蔡依林':'蔡依林','蔡依林 Jolin Tsai':'蔡依林','Jolin Tsai':'蔡依林','JOLIN':'蔡依林','Elva Hsiao 蕭亞軒':'蕭亞軒','汪峯':'汪峰','隔壁老樊_樊凱傑':'隔壁老樊','Pakho Chau周柏豪':'周柏豪','周柏豪 Pakho Chau':'周柏豪','陳蕾 Panther Chan':'陳蕾','Khalil Fong 方大同':'方大同','Leehom Wang (王力宏)':'王力宏','王力宏 Leehom Wang':'王力宏','陶喆 David Tao':'陶喆','HANA菊梓喬':'菊梓喬'}
CANT = set('陳奕迅 張學友 劉德華 黎明 郭富城 張國榮 梅艷芳 譚詠麟 許冠傑 李克勤 張敬軒 容祖兒 楊千嬅 鄭秀文 陳慧琳 陳慧嫻 林子祥 羅文 甄妮 徐小鳳 汪明荃 鄭少秋 陳百強 關正傑 關淑怡 彭羚 蘇永康 梁漢文 許志安 鄭中基 謝霆鋒 陳小春 鄭伊健 古巨基 梁詠琪 Twins 草蜢 達明一派 Beyond 葉蒨文 林憶蓮 關菊英 呂方 張智霖 吳國敬 側田 謝安琪 薛凱琪 何韻詩 麥浚龍 林家謙 姜濤 MIRROR 陳卓賢 柳應廷 呂爵安 MC張天賦 林峯 吳業坤 洪卓立 關智斌 鍾嘉欣 胡鴻鈞 菊梓喬 谷婭溦 譚嘉儀 吳若希 連詩雅 衛蘭 王菀之 泳兒 馮允謙 陳柏宇 周柏豪 林奕匡 陳凱詠 洪嘉豪 陳蕾 陳健安 盧瀚霆 周國賢'.split()) | {'Dear Jane','RubberBand','Supper Moment'}
def norm(s):
    s = unicodedata.normalize('NFKC', s or '').lower()
    s = re.sub(r'[\s\-–—_·・,，。!！?？:：;；\'"“”‘’()（）\[\]【】《》<>|/\\&+]', '', s)
    return s.replace('説','說').replace('裏','裡').replace('峯','峰').replace('嫺','嫻').replace('杰','傑').replace('体','體').replace('裡','里')
def clean_singer(s):
    s = (s or '').strip().strip('|').strip()
    s = re.sub(r'\s*-\s*Topic$', '', s)
    s = re.sub(r'\s*(Official.*|官方.*)$', '', s, flags=re.I).strip(' -·|#@')
    if ' #' in s: s = s.split(' #')[0]
    return ALIASES.get(s, s)
VERSION = re.compile(r'\s*[\(\（][^)\）]*(Live|Piano|KTV|版|Version|Remix|Cover|Acoustic|Demo|伴奏|Karaoke|Official|feat\.?|粵語|國語|Mandarin|Cantonese|劇場|消音|MMO|Alternative|Fight For|FIRST TAKE|HQ|TVB|電影|主題曲|片尾曲|插曲|廣告|合唱|獨唱|女版|男版)[^)\）]*[\)\）]\s*$', re.I)
def base_title(t):
    t = t.strip()
    for _ in range(4):
        t2 = VERSION.sub('', t).strip(' -–—|·')
        t2 = re.sub(r'\s*[-–]\s*(Live|Remix|Cover|Acoustic|Demo|Piano|KTV).*$', '', t2, flags=re.I).strip()
        t2 = re.sub(r'\s+(Live|Remix|Cover|Piano|KTV版|KTV Version)$', '', t2, flags=re.I).strip()
        if t2 == t: break
        t = t2
    return t.strip(' -–—|·')
def extract_title(raw, singer):
    t = raw.strip()
    m = re.search(r'《([^》]{1,60})》', t)
    if m and len(t) > len(m.group(0)) + 2:
        inner = re.sub(r'\s+(Official|MV).*$', '', m.group(1).strip(), flags=re.I)
        inner = re.sub(r'(?<=[\u4e00-\u9fff])\s+[A-Z][A-Za-z\'’,!? ]+$', '', inner).strip()
        return base_title(inner)
    m = re.search(r'[【\[]([^】\]]{1,60})[】\]]', t)
    if m and singer and norm(singer) in norm(t[:m.start()+2]):
        inner = re.sub(r'\s+(Official|MV|Music Video).*$', '', m.group(1).strip(), flags=re.I)
        inner = re.sub(r'(?<=[\u4e00-\u9fff])\s+[A-Za-z][A-Za-z\'’,!? ]*$', '', inner).strip()
        if inner and not re.search(r'專輯|Album', inner): return base_title(inner)
    t = re.sub(r'【[^】]*】', ' ', t); t = re.sub(r'\[[^\]]*\]', ' ', t)
    m = re.match(r'^(.{1,40}?)\s*[-–—]\s*(.+)$', t)
    if m:
        pre, rest = m.group(1).strip(), m.group(2).strip()
        if singer and (norm(pre) == norm(singer) or norm(singer) in norm(pre) or clean_singer(pre) == singer): t = rest
    if singer and t.startswith(singer + ' '): t = t[len(singer)+1:].strip()
    for alias, canon in ALIASES.items():
        if canon == singer and (t.startswith(alias + ' ') or t.startswith(alias + '-')):
            t = t[len(alias)+1:].strip(); break
    t = re.sub(r'\s*\(?\b(Official Music Video|Official MV|Official Video|Official Audio|Official Lyric Video|Lyric Video|Lyrics Video|Music Video|Official Visualizer|Visualizer|Official Dance Version|Dance Version|MV|HD|4K|1080P)\b\)?\s*$', '', t, flags=re.I)
    t = re.sub(r'\s*[-–]\s*(Official.*|Lyrics.*|歌詞.*|字幕.*|Jyutping.*|Cantonese.*)$', '', t, flags=re.I)
    t = re.sub(r'\s*\([^)]*(歌詞|字幕|官方|完整高清|高清音|自製)[^)]*\)\s*$', '', t)
    t = re.sub(r'\s+(4K|HD|Official).*$', '', t, flags=re.I) if HAN.search(t) else t
    if HAN.search(t):
        t = re.sub(r'(?<=[\u4e00-\u9fff])\s+[A-Z][A-Za-z\'’,!? ]{2,60}$', '', t).strip()
    t = re.sub(r'\s+', ' ', t).strip(' -–—|·#')
    t = re.sub(r'^#[^ ]+\s*', '', t); t = t.strip('〈〉')
    return base_title(t)
def load(lang):
    rows = []
    for line in open(BASE/f'clean/{lang}.txt', encoding='utf-8'):
        line = line.rstrip('\n')
        if '|' in line:
            t, s = line.rsplit('|', 1); rows.append([t.strip(), s.strip()])
    return rows
clean = {k: load(k) for k in ('cantonese','mandarin','unknown-lang')}
before_counts = {k: len(v) for k, v in clean.items()}
removed_dup = []
for lang, rows in clean.items():
    seen = {}; out = []
    for t, s in rows:
        k = norm(t)
        if k in seen:
            prev = out[seen[k]]
            if CHANNEL.search(prev[1]) and not CHANNEL.search(s):
                removed_dup.append((lang, prev[0], prev[1], 'replaced by ' + s)); out[seen[k]] = [t, s]
            else: removed_dup.append((lang, t, s, 'dup of ' + prev[0] + '|' + prev[1]))
            continue
        seen[k] = len(out); out.append([t, s])
    clean[lang] = out
cant_keys = {(norm(t), norm(s)) for t, s in clean['cantonese']}
removed_both = []; out = []
for t, s in clean['mandarin']:
    if (norm(t), norm(s)) in cant_keys: removed_both.append((t, s)); continue
    out.append([t, s])
clean['mandarin'] = out
fixed = []
for lang, rows in clean.items():
    for r in rows:
        if r[0] == '一個人' and CHANNEL.search(r[1]): fixed.append((lang, r[0], r[1])); r[1] = '伍佰 & China Blue、楊乃文'
        if r[0] == '最初的地方' and not HAN.search(r[1]): fixed.append((lang, r[0], r[1])); r[1] = '楊乃文、伍佰'
existing = {}
for lang, rows in clean.items():
    for t, s in rows: existing.setdefault(norm(base_title(t)), (lang, t, s))
def singer_counts(singer):
    return tuple(sum(1 for t, s in clean[k] if norm(singer) in norm(s)) for k in ('cantonese','mandarin','unknown-lang'))
sections = []
for path in sorted((BASE/'raw-singers-v2/batches').glob('*.txt')):
    cur = None; prose = None
    for line in path.read_text(encoding='utf-8', errors='ignore').splitlines():
        line = line.strip()
        if not line: continue
        m = re.match(r'^(.+?)[：:]\s*(语言标签|标签|語言標籤)', line)
        if m: prose = m.group(1).strip(); continue
        m = re.match(r'^(.+?)\s+START$', line)
        if m: cur = (clean_singer(m.group(1)), [], path.name); sections.append(cur); continue
        if re.match(r'^.+?\s+END$', line): cur = None; continue
        if line == 'START': cur = (clean_singer(prose or '?'), [], path.name); sections.append(cur); continue
        if line == 'END': cur = None; continue
        if line.startswith('START '):
            name = re.split(r'[（(]| chips| count=| 搜索', line[6:].strip())[0].strip()
            cur = (clean_singer(name), [], path.name); sections.append(cur); continue
        if line.startswith('END '): cur = None; continue
        if cur is None: continue
        if line.startswith('[') and '标签' in line: continue
        if '|' in line:
            t, s = line.rsplit('|', 1); cur[1].append((t.strip(), s.strip()))
wu = [l.rstrip('\n').rsplit('|', 1) for l in open(BASE/'raw-singers/伍佰.txt', encoding='utf-8') if '|' in l]
sections.append(('伍佰', [(t.strip(), s.strip()) for t, s in wu], 'raw-singers/伍佰.txt'))
added = collections.Counter(); per = {}; lang_dec = []
for singer, entries, source in sections:
    nc, nm, nu = singer_counts(singer)
    st = per.setdefault(singer, {'raw':0,'added':0,'bc':nc,'bm':nm,'bu':nu,'new':[],'junk':0,'dup':0,'unrel':0,'src':set()})
    st['raw'] += len(entries); st['src'].add(source)
    for raw_t, raw_s in entries:
        if JUNK.search(raw_t) and not (re.search(r'《[^》]+》', raw_t) and not re.search(r'原曲|翻唱|Cover|晴天林', raw_t)): st['junk'] += 1; continue
        s_clean = clean_singer(raw_s)
        in_s = norm(singer) in norm(raw_s) or norm(singer) in norm(s_clean)
        in_t = norm(singer) in norm(raw_t) or any(norm(a) in norm(raw_t) for a, c in ALIASES.items() if c == singer)
        if not in_s and not in_t: st['unrel'] += 1; continue
        title = extract_title(raw_t, singer)
        if not title: st['junk'] += 1; continue
        if KANA.search(title) and not HAN.search(title): st['junk'] += 1; continue
        if HANGUL.search(title): st['junk'] += 1; continue
        if not HAN.search(title) and singer not in CANT and not HAN.search(singer): st['junk'] += 1; continue
        if JUNK.search(title) or norm(title) == norm(singer) or (len(singer)>=2 and singer in title and len(title)>len(singer)+1): st['junk'] += 1; continue
        if len(title) > 45 and (CHANNEL.search(raw_s) or 'Official' in raw_t): st['junk'] += 1; continue
        if norm(title) in existing: st['dup'] += 1; continue
        if re.search(r'粵語|廣東版|Cantonese', raw_t): lang, why = 'cantonese', 'title marker 粵語'
        elif re.search(r'國語|Mandarin', raw_t): lang, why = 'mandarin', 'title marker 國語'
        elif nc > nm: lang, why = 'cantonese', f'singer majority 粵{nc}/國{nm}'
        elif nm > nc: lang, why = 'mandarin', f'singer majority 粵{nc}/國{nm}'
        elif singer in CANT: lang, why = 'cantonese', 'known Cantonese act'
        else: lang, why = 'mandarin', 'default mandarin'
        if in_s and not CHANNEL.search(raw_s) and len(s_clean) <= 30:
            attr = s_clean
            for a, c in ALIASES.items():
                if a in attr: attr = attr.replace(a, c)
            if norm(attr) == norm(singer): attr = singer
        else: attr = singer
        clean[lang].append([title, attr]); existing[norm(title)] = (lang, title, attr)
        added[lang] += 1; st['added'] += 1; st['new'].append(f'{title}|{attr} [{lang}]')
        lang_dec.append(f'{title}|{attr} -> {lang} ({why})')
verify = []
for lang, rows in clean.items():
    c = collections.Counter(norm(t) for t, s in rows)
    dups = [t for t, n in c.items() if n > 1]
    verify.append(f'{lang}: {len(rows)} rows, duplicate normalised titles: {len(dups)} {dups[:10]}')
R = []
R.append('DimSing singer补抓 merge report')
R.append(f'apply={APPLY} date={datetime.date.today()}')
R.append(f'Before: {before_counts} total={sum(before_counts.values())}')
R.append(f'Removed within-file duplicate titles: {len(removed_dup)}')
for r in removed_dup: R.append(f'  dup-removed {r}')
R.append(f'Removed mandarin both-lang copies (same title+same singer in cantonese): {len(removed_both)}')
R.append(f'伍佰 attribution fixes: {fixed}')
R.append(f"Added new: cantonese={added['cantonese']} mandarin={added['mandarin']} unknown={added['unknown-lang']} total={sum(added.values())}")
R.append('After: ' + ', '.join(f'{k}={len(v)}' for k, v in clean.items()) + f" total rows={sum(len(v) for v in clean.values())}")
R.append('Verify: ' + ' | '.join(verify))
R.append('')
R.append('Per-singer (before = clean entries with singer in singer-field 粵/國/未知 at first section; added = new unique titles):')
for singer in sorted(per, key=lambda x: -per[x]['added']):
    st = per[singer]
    R.append(f"{singer}: raw={st['raw']} before 粵{st['bc']}/國{st['bm']}/未知{st['bu']} added={st['added']} dup={st['dup']} junk={st['junk']} unrelated={st['unrel']} src={','.join(sorted(st['src']))}")
    if st['new']: R.append('  NEW: ' + '; '.join(st['new']))
R.append('')
R.append('Language decisions for new songs:')
R.extend('  ' + d for d in lang_dec)
R.append('')
R.append('Suspicious lows / partial (batch notes, not fixed by merge):')
R.append('  徐佳瑩: batch-luguangzhong only 1 entry via singer tag - likely incomplete, re-extract recommended.')
R.append('  楊千嬅: batch-chenhuixian tag method ~5 entries - likely incomplete.')
R.append('  陳慧琳: batch-chenhuixian tag method small (~7) - likely incomplete.')
R.append('  李宇春: batch-huachenyu 2 entries - likely incomplete.')
R.append('  陳奕迅: main search 498 / tag 979 NOT fully transcribed - partial.')
R.append('  張敬軒: main search 193 NOT fully transcribed - partial.')
R.append('  謝安琪: main search 67, tag transcription partial.')
R.append('  龐龍: only 1 unrelated-looking entry - no songs recovered.')
R.append('  崔健/竇唯/鄭鈞/唐朝樂隊: 0 entries in batches.')
R.append('  Some batches are cleaned subsets / singer-field-only / singer-tag lists; channel-title songs there may still be missing.')
(BASE/'raw-singers-v2/merge-report.txt').write_text('\n'.join(R) + '\n', encoding='utf-8')
print('\n'.join(R[:12])); print('sections', len(sections), 'singers', len(per))
if APPLY:
    bak = BASE/f"clean/backup-pre-merge-{datetime.date.today()}"; bak.mkdir(exist_ok=True)
    for k in clean: shutil.copy(BASE/f'clean/{k}.txt', bak/f'{k}.txt')
    for lang, rows in clean.items():
        rows = sorted(rows, key=lambda r: (r[1], r[0]))
        (BASE/f'clean/{lang}.txt').write_text('\n'.join(f'{t}|{s}' for t, s in rows) + '\n', encoding='utf-8')
    print('applied, backup', bak)
else: print('dry-run only')
