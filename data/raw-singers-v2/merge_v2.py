#!/usr/bin/env python3
"""Merge raw-singers-v2/*.txt into clean/cantonese.txt + clean/mandarin.txt.
Dry-run by default; --apply writes. Conservative: only adds titles not already
present (exact title) in either clean file. Channel-title cleaning extracts
【...】 / [...] song names when the searched singer appears in the title.
Language: file header chips alone cannot assign per-song language, so new
songs default to mandarin unless the singer's existing clean songs are
majority cantonese; every such decision is listed in merge-report.txt for review.
"""
import os, re, sys, glob

BASE = os.path.expanduser('~/workspace/dimsing-full-songbook')
APPLY = '--apply' in sys.argv

def load_clean(lang):
    rows = []
    p = f'{BASE}/clean/{lang}.txt'
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            if '|' in line:
                t, s = line.rstrip('\n').split('|', 1)
                rows.append((t.strip(), s.strip()))
    return rows

cant, mand = load_clean('cantonese'), load_clean('mandarin')
existing_titles = {t for t, s in cant + mand}

def clean_title(title, singer):
    # channel-title: "李宗盛 Jonathan Lee【凡人歌 ...】Official..." -> 凡人歌
    if singer in title:
        m = re.search(r'[【\[]([^】\]]+)[】\]]', title)
        if m:
            inner = re.sub(r'\s+(Official|MV|Music Video).*$', '', m.group(1), flags=re.I).strip()
            # strip trailing english gloss after CJK
            inner = re.sub(r'(?<=[\u4e00-\u9fff])\s+[A-Za-z][A-Za-z ]*$', '', inner).strip()
            if inner:
                return inner
    return title.strip()

report, added_c, added_m = [], [], []
for path in sorted(glob.glob(f'{BASE}/raw-singers-v2/*.txt')):
    if os.path.basename(path) in ('batches.txt',):
        continue
    singer = os.path.splitext(os.path.basename(path))[0]
    lines = [l.rstrip('\n') for l in open(path, encoding='utf-8') if '|' in l]
    before = len({t for t, s in cant + mand if singer in s})
    # majority language of existing songs for this singer
    nc = len({t for t, s in cant if singer in s}); nm = len({t for t, s in mand if singer in s})
    target = 'cantonese' if nc > nm else 'mandarin'
    new = []
    seen = set()
    for line in lines:
        t, s = line.split('|', 1)
        t = clean_title(t.strip(), singer)
        if not t or t in existing_titles or t in seen:
            continue
        # skip obvious non-songs
        if re.search(r'演唱會全紀錄|Official Live Video$', t) and singer not in s:
            continue
        seen.add(t); new.append((t, singer if singer not in s else s.strip()))
    for t, s in new:
        (added_c if target == 'cantonese' else added_m).append((t, s))
        existing_titles.add(t)
    report.append(f'{singer}: raw={len(lines)} before={before} added={len(new)} -> {target} (existing 粵{nc}/國{nm})'
                  + ('' if new else '') + (f'  NEW: {"; ".join(t for t,_ in new)}' if new else ''))

report.append(f'\nTOTAL added cantonese={len(added_c)} mandarin={len(added_m)} apply={APPLY}')
open(f'{BASE}/raw-singers-v2/merge-report.txt', 'w', encoding='utf-8').write('\n'.join(report) + '\n')
print('\n'.join(report[-3:]))
if APPLY:
    with open(f'{BASE}/clean/cantonese.txt', 'a', encoding='utf-8') as f:
        for t, s in added_c: f.write(f'{t}|{s}\n')
    with open(f'{BASE}/clean/mandarin.txt', 'a', encoding='utf-8') as f:
        for t, s in added_m: f.write(f'{t}|{s}\n')
    print('applied')
else:
    print('dry-run only; see merge-report.txt')
