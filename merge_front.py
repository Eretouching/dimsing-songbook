#!/usr/bin/env python3
import re, pathlib
from opencc import OpenCC
from pypinyin import lazy_pinyin
s2t = OpenCC('s2t')
BASE = pathlib.Path.home()/'workspace/dimsing-full-songbook'
clean = []
for fn, lang in [('cantonese.txt','粵'),('mandarin.txt',''),('unknown-lang.txt','')]:
    for line in open(BASE/'clean'/fn, encoding='utf-8'):
        if '|' not in line:
            continue
        t, s = line.rstrip('\n').rsplit('|', 1)
        clean.append((t.strip(), s.strip(), lang))

def norm(t):
    t = s2t.convert(t.strip())
    t = t.replace('遊','游').replace('説','說').replace('裏','里').replace('麽','麼').replace('嫺','嫻').replace('為','为').replace('爲','为').replace('溼','湿').replace('濕','湿').replace('歎','叹').replace('嘆','叹').replace('硃','朱').replace('℃','度')
    t = re.sub(r'[\s·・,，。!！?？《》「」『』()（）\[\]【】\-—~～\'"°℃]', '', t)
    return t.lower()

exact = {}
for t, s, lang in clean:
    exact.setdefault(norm(t), []).append((t, s, lang))
clean_norm = [(norm(t), t, s, lang) for t, s, lang in clean]

def find(title, singer):
    k = norm(title)
    sh = s2t.convert(singer)
    if k in exact:
        hits = exact[k]
        for h in hits:
            if sh and (sh in h[1] or h[1] in sh):
                return h
        return hits[0]
    if len(k) >= 3:
        cands = [(t,s,lang) for nk,t,s,lang in clean_norm if nk.startswith(k) and len(nk) <= len(k)+12]
        if cands:
            for h in cands:
                if sh and sh in h[1]:
                    return h
            return cands[0]
    return None

def pykey(s):
    return ''.join(lazy_pinyin(s)).lower()

HOT_DROP = set("食等睡等 昨天今天 老朋友 过海 远距离 让你知道 等晴天 冷色调 向野 相见恨早 过活 抓住我 百年好合 值得纪念的垃圾 尘埃 月亮桥 失眠信 任天堂 失温拥抱 琥珀色的情话 要去什么地方 不情之请 牵挂 不奉陪 必巡 若无你我欲去佗位 幸福在歌唱 看着我的眼睛说 像晴天像雨天 任性 对等关系 甲乙丙丁 蘑菇浓汤 晚安大小姐 写不来情歌 阿嬷 落 异客 列车开往春天 月亮照山川 有风无风皆自由 此生无憾 相思的债 吉时未到 会魔法的老人 雪Distance 一个俗人 失语者 梦里花 听悲伤的情歌 叹云兮 赐我 骗子 等不来花开 苏幕遮 百花香 清新的小女孩 欧若拉 可能的夏天 哈尼宝贝 重生 暗示分离 不爱我就别伤害我 宠爱吖 离岸 山楂树之恋 把孤独当作晚餐 爱情错觉 撕夜 万爱千恩 遇到 走火入魔 如果的事 叹 寂寞才说爱 隔岸观火 后来我们的爱 用力活着".split())

CHAPTERS = [
    ('hot-pop-raw.txt','hot-pop-merged.txt','热歌·流行榜（抖音热歌2021-2026+华语流行/KTV必唱合并）',HOT_DROP),
    ('classic-raw.txt','classic-merged.txt','经典老歌（五六十年代出生/中老年KTV+红歌民歌+粤语老歌）',set()),
    ('80s-raw.txt','80s-merged.txt','80后爱唱（80后KTV必唱/青春回忆）',set()),
    ('90s-raw.txt','90s-merged.txt','90后爱唱（90后KTV必唱/青春歌单）',set()),
]
SOURCES = """来源（2026-12-31 网络搜索合并，非官方榜单）:
- 抖音热歌2025/2024/2023/2022/2021: zh.accio.com抖音流行趋势榜, douyin.com年度热歌盘点, uptogo.com.tw抖音神曲, 52gepu.com抖音最火歌曲, modernke.com抖音爆红2020-2024, m.pangjun.com, podcasts.apple.com抖音热歌排行榜
- 华语流行/KTV: nightdeptt.com好乐迪钱柜点播榜, hatnhaunghe.com 2026 KTV热门歌(KKBOX年度榜), sviewstudios.com华语经典金曲, cazhi.com100首必听流行, sina.cn华语新歌流行榜2026
- 经典老歌: sviewstudios.com, zhishi.ermeiti.com, xiaofei.love KTV点歌台, strlip.cn老山歌, 52gepu.com五六十年代老歌, zhuanlan.zhihu.com香港流行乐黄金二十年, waha.cc 888首KTV经典老歌
- 80后: 108qi.com/whdslt.com 80后KTV必点金曲, 2kge.com适合80后的老歌, bilibili.com 80后最爱听150首, 52gepu.com 80后老歌500首
- 90后: ap142.zuw8.com 90后KTV点歌, xlebbs.com 8090后KTV必点310首, m.bxdyljx.com 90后经典老歌, sgogo.com QQ音乐三巨头许嵩汪苏泷徐良, baywatch.cn 90后ktv必点
标记: ● = 已在DimSing曲库(clean 12370首)核实有; 无点 = clean中未找到, DimSing站内待复查(浏览器最多3窗口), 暂按暂无列, 可贴YouTube链接添加。
排序: ●有的在前按歌名拼音, 无点的在后按歌名拼音。
"""

for raw, out, title, drop in CHAPTERS:
    seen, rows = set(), []
    for line in open(BASE/raw, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#') or '|' not in line:
            continue
        t, s = [x.strip() for x in line.split('|', 1)]
        if t in drop:
            continue
        k = norm(t)
        if k in seen:
            continue
        seen.add(k)
        hit = find(t, s)
        rows.append(dict(title=s2t.convert(t), singer=s2t.convert(s), hit=hit))
    rows.sort(key=lambda r: (0 if r['hit'] else 1, pykey(r['title']), r['title']))
    dotted = [r for r in rows if r['hit']]
    undotted = [r for r in rows if not r['hit']]
    with open(BASE/out, 'w', encoding='utf-8') as f:
        f.write(f"# {title}\n# 共{len(rows)}首 ●有{len(dotted)} 无点{len(undotted)}\n")
        f.write(SOURCES + "\n")
        for r in rows:
            mark = '●' if r['hit'] else ' '
            lang = '（粵）' if r['hit'] and r['hit'][2]=='粵' else ''
            extra = f"  [曲库:{r['hit'][0]}|{r['hit'][1]}]" if r['hit'] and norm(r['hit'][0])!=norm(r['title']) else ''
            f.write(f"{mark}{r['title']}{lang}|{r['singer']}{extra}\n")
    print(out, 'total', len(rows), 'dotted', len(dotted), 'undotted', len(undotted))
    print(' UNDOTTED:', '、'.join(r['title'] for r in undotted))
