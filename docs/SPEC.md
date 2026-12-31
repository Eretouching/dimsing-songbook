
## Binding (confirmed by Meng 2026-12-31)
- Spiral/comb binding (Officeworks print counter), clear cover + hard back.
- Layout: leave ~1cm extra binding margin on the left (binding edge) so punched holes don't hit text.
- Meng leaning perfect-bound (胶装, glued spine like a real songbook), A5 half-A4 dictionary size, smooth/glossy cover feel (光滑材质). Lulu quote requested. Spiral margin note above may be superseded if perfect-bound chosen.
- CONFIRMED 2026-12-31: A5 perfect-bound, interior smooth thin (80# coated white = smooth; premium B&W optional), cover MATTE (哑光), manga-book feel.
- Lulu quotes 2026-12-31 (1 copy, ship AU $12.50, excl tax): A5 128pp standard $20.25 total; +80# coated $20.98; premium B&W+coated $22.51. A5 160pp std $21.48. A4 64pp $18.85. Cover gloss=matte price. Production 3-5 business days + shipping.

## Extraction status 2026-12-31 04:51
- e-粵語: saved 1-3000 (chunk3 short 2), reported to 3165 (3001-3165 unsaved, in handoffs), 3166-4275 blocked by DimSing tab-conflict while parallel threads run. Retry after other threads finish.
- e-國語: 1-600 reported, 601-1200 in progress.
- 的-粵語: 601-end saved (472); 1-600 reported only, re-extract later if needed.
- 的-國語: saved 1-600 + 601-end (563).
- 歌-粵語: saved 1-600; 601-end + 歌-國語 in progress.
- Chunk saving: extract START/END sections from subagent-output files with regex.
- Layout question 2026-12-31: Meng asked if layout = singer-name order once + pinyin-initial order again. Earlier proposal was popular + pinyin, no singer chapter (to save pages). Awaiting his choice: singer+pinyin doubles pages.
- 2026-12-31 Meng: many singers obscure; wants singers familiar to people born in the 1980s (80后). Interpretation pending: singer chapter limited to well-known 80后-familiar singers, pinyin chapter full catalogue.
- Corrected: singer chapter = singers familiar to BOTH 80后 and 90后 (born 1980s and 1990s). Pinyin chapter full.
- 2026-12-31 Meng: also extract by familiar singer names (80/90后) to fill gaps beyond letter/common-word searches. Singer list: singers-8090.txt. Dedupe against existing raw.

## Singer chapter criteria update (2026-12-31)
Not only 80后/90后-familiar singers: also include very famous older singers, e.g. Beyond, 蔡琴, 鄧麗君 (Meng named these). Screen list shown to Meng before typesetting.
Meng 2026-12-31: he cannot recall all names himself; Muse to make singer list as complete/perfect as possible across eras (Mandarin/Cantonese/Taiwan/HK/mainland, bands/duos), then show for review.

- 2026-12-31 Meng: same song different versions do NOT list repeatedly; catalogue only to know if DimSing has song. One entry per song title+singer, drop Live/cover/channel variants.

- 2026-12-31 Meng layout: THREE columns to save paper. Singer chapter songs are subset of full catalogue, no deletion. Singers ordered by pinyin initial (刘德华 L, 张学友 Z), songs under singer by title pinyin A-Z.

- 2026-12-31 Meng: long titles keep original, wrap to next line, do NOT shorten. Sample v1 too dense/ugly/headache. Prefer airy readable layout even if more pages.

- 2026-12-31 Meng: print is BLACK & WHITE. No big dark header bar (prints too dark/ugly). Light header, B&W-safe greys only.

- 2026-12-31 Meng: song in both Cantonese and Mandarin must NOT appear twice. One entry only (mark 粵/國).
- Mark format: （國）（粵） brackets after title/singer.
- 2026-12-31 Meng: header pinyin/section marker on RIGHT/outer edge, not left binding side, for flipping lookup. Alternate outer edge on facing pages.
- Single-sided printing; header marker always RIGHT on every page.
- 2026-12-31 Meng: Mandarin （國） mark not needed; only mark Cantonese （粵） (default unmarked = Mandarin).
- Before typesetting: re-extract each screened singer individually on DimSing and merge; broad search missed channel-title songs (Zhou Huajian/Li Zongsheng/Wu Bai examples 2026-12-31).

## 2026-12-31 前置章节
Meng: 加入热门歌曲、经典老歌、合唱/适合合唱的章节，放在拼音目录前面，歌曲为全目录子集。
- 2026-12-31 Meng: 前面榜单从网络搜近几年抖音热歌+流行歌曲，合并成一份；DimSing有的前面标圆点●单列在前面，没有的不标点。
