# DimSing 全中文歌本 — 清洗後數據 (cleaned, NOT typeset)

Generated 2026-12-31 by `clean.py` from `../raw/` (82 files) + `../raw-singers/` (167 files).
Spec: `../SPEC.md`. Final book NOT typeset yet — singer list awaits Meng review.

## Meng correction applied (2026-12-31)
Same song, different versions: **one entry per song only**. Live / cover / remix /
channel variants collapsed. Catalogue purpose: know whether DimSing has the song.
Implementation: version suffixes stripped from titles; dedupe by normalised
title **per language** (粵語/國語分開, same title in both kept in both, 184 such);
when several singers have the same title, keep the most famous / most frequent
singer as the single listed name. Verified: 0 duplicate titles within
cantonese.txt, mandarin.txt, unknown-lang.txt.

## Verified counts (stats.txt)
- Raw input lines: raw 29,289 + raw-singers 3,372 (incl. START/END wrappers)
- Kept before dedupe: 28,724
- Excluded: 3,935 (see excluded.txt, with reason + source per line)
- **Clean unique songs: 11,385**
  - Cantonese (incl. both-lang): 7,116
  - Mandarin (incl. both-lang): 4,085
  - Both Cantonese+Mandarin: 184
  - Unknown language (singer-file only, not classified): 368
- Distinct singer names in clean data: 3,948 (most are obscure/channel-ish;
  singer chapter uses screened list only)

## Exclusions by reason
- singer is channel/label, unrecoverable: 1,260
- TV-show / live-stream / karaoke-backing / medley junk: 1,244
- worship / religious / community: 637
- non-Chinese (no Han in title or singer): 584
- children / nursery: 161
- empty title after clean: 28; Korean: 15; no separator: 4; Japanese: 2

## Cleaning rules
- Title: 《…》 extracted; 【…】/[…] tags, Official MV/Lyrics/HD/4K suffixes,
  singer-prefix "X - title" stripped; Traditional characters retained.
- Singer: "- Topic", Official/官方 suffixes stripped; alias map merges
  e.g. Eason Chan 陳奕迅→陳奕迅, G.E.M.鄧紫棋→鄧紫棋, S.H.E→SHE, BEYOND→Beyond.
- Channel/label singers (英皇娛樂, universalmusichk, Timeless Music, 環星音樂,
  晴天林, karaoke channels…) replaced by singer parsed from title, else excluded.
- Language from source filename (cantonese/mandarin); singer-file entries
  classified Cantonese only for known Cantonese acts, else unknown-lang.

## Known gaps / limits (honest)
1. **e+粵語 raw files only cover 1–3000** (chunk 1201–1800 short by 2).
   Chunks 3001–4275+ were reported in browser handoffs but NOT saved into
   raw/ as of this clean — so Cantonese tail (~1,275+ entries, many dupes/
   dirty) is missing from these counts. Re-run clean.py after saving them.
2. Singer files are mostly truncated subsets, not full discographies;
   per-singer counts understate DimSing. Some screened singers show 0
   (齊豫, 毛阿敏, 韓紅, 崔健, 汪峰, 朴樹, 伍佰, 張杰, 菊梓喬…) — flagged in
   singer-screened-for-review.md; they may exist on DimSing but were not
   captured / were merged under same-title songs by other singers.
3. One-entry-per-title means same-title different songs (rare) and
   duet/cover singers are not listed separately — by Meng's instruction.
4. Some titles still carry YouTube wording (long titles, feat., English
   tails); singer names include obscure acts in full catalogue. Pinyin
   chapter will need a final title-length pass at typesetting.
5. Completeness cannot be proven 100%: extraction was search-union
   (letter e + common words + surnames + singer names), no official total.

## Files
- `cantonese.txt` / `mandarin.txt` / `unknown-lang.txt` — title|singer, one per song
- `all-clean.csv` — title,singer,lang,source
- `excluded.txt` — reason, source, original line
- `singer-screened-for-review.md` — 194 singers for Meng review before typesetting
- `stats.txt`, `clean.py` (rerunnable)
