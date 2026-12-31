# Singer re-extraction v2 — browser work required

Meng authorised 2026-12-31: re-extract each screened singer individually on DimSing and merge, parallel multi-window.

## Scope
- Source list: `../clean/singer-screened-for-review.md` — 194 entries, 193 unique (伍佰 listed twice).
- Queue: `manifest.csv` (before counts, status=pending), `batches.txt` (25 batches of 8 singers).
- Save each singer immediately to `raw-singers-v2/<singer>.txt` as soon as its search returns; do not wait for a whole batch. Interruption must not lose data.

## Per-singer browser instructions (exact)
For singer NAME:
1. Open https://dimsing.com/ in a new browser window/tab (parallel windows, Meng wants multi-thread).
2. Search NAME exactly as in manifest (Traditional as listed; e.g. SHE, A-Lin, MC張天賦, Dear Jane as written).
3. Do NOT sign in, play, queue, or add to playlist.
4. Record chip counts: 全部 / 粵語 / 國語 (and other languages if shown).
5. With 全部 (no language filter), scroll fully to footer / no more results.
6. Extract every result in page order, exact displayed `title|singer`, no cleaning, no dedupe, no reordering, long titles verbatim.
7. If 全部 count is large (>~200, e.g. 陳奕迅), still scroll fully; if the list truncates/loops, report the exact stopping point, last title, and count reached instead of claiming complete.
8. Also note singer-entry chips shown (e.g. "NAME 歌手 · N 首") separately; do not count them as songs.

## File format per singer
```
START singer-NAME chips: 全部=N 粵語=N 國語=N
title|singer
...
END count=N, last title=<exact last title>
```
Verify: END count == number of title|singer lines; if chip 全部 differs, keep both numbers and flag discrepancy in the report (chip counts have mismatched listable results before).

## After extraction (merge step, not browser)
Run `merge_v2.py --dry-run` first, review `merge-report.txt`, then `merge_v2.py --apply`.
Merge rules (SPEC.md):
- One entry per song; drop Live/cover/channel variants of same song.
- Channel-title entries: singer name in title + channel/label as singer -> extract real song title (e.g. 【凡人歌】), singer = searched singer.
- Add missing songs to clean/cantonese.txt or clean/mandarin.txt by language chip where determinable; else mandarin default and note it in report. Both-language song: single entry only, mark （粵） only (Mandarin unmarked).
- Long titles keep original, wrap, never shorten.
- Report per singer before/after, total added, failures/discrepancies.
