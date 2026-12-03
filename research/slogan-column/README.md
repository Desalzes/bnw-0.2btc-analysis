# What the BITCOIN column selects in the protest slogans

Research note, December 3, 2026. The original image supports one painted word per row. A second reading yields one English BIP39 entry per row, including three shorter words. Whether the artist meant those entries to be read in phrase order remains open.

![Upright slogan crop with the BITCOIN column marked; pedestal lettering controls below](bnw-slogan-column.png)

## Two readings of the same letters

Rotate the slogans 90° clockwise. For each letter in the vertical BITCOIN, identify the painted word containing it. First check exact whole-word membership. Then enumerate **every contiguous substring of that word containing the marked character** and keep exact entries in the [English BIP39 list](../../puzzles/btc-02-picture/harness/english.txt). Use ordinary lowercase comparison, keeping the original spelling. Each row gives exactly one entry under the second rule.

| Row | Containing word and marked letter | Whole word in list | Unique substring | Position of marked letter within painted word |
|---|---|---|---|---:|
| 1 | **B**LACK | yes | BLACK | 1 |
| 2 | L**I**VES | no | LIVE | 2 |
| 3 | MA**T**TER | yes | MATTER | 3 |
| 4 | JUSTI**C**E | no | ICE | 6 |
| 5 | P**O**LICE | yes | POLICE | 2 |
| 6 | K**I**LLING | no | ILL | 2 |
| 7 | O**N**e | yes | ONE | 2 |

Two neighboring rows end in ICE. In JUSTICE, the C picks ICE and excludes JUST. In POLICE, the O excludes ICE and picks the whole word. The first I of KILLING falls in ILL. The second I in the very same word gives zero entries. The last N selects ONe, next to the small e visible in the original.

## Does the geometry make those choices?

The [check](check.py) uses the [canonical artwork](../../puzzles/btc-02-picture/artifacts/puzzle.png). Its upright crop comes from original coordinates (1105, 38) to (1317, 432), right and bottom exclusive. The coordinates below count native pixels from the left of the upright crop. Manually boxed glyphs include every occurrence of the required character in each painted row. A column qualifies when at least one pixel of the glyph is dark enough at that x. The calculation uses three grayscale cutoffs, without rescaling or adjusting the tilt.

At cutoff 105, five columns (x = 145–149 inclusive) touch the seven letters of BITCOIN. Refit using any six rows and inspect the omitted row. All seven omissions recover the observed character occurrence. The ambiguous cases below give the distance from the six-row intersection to the nearest qualifying ink column of the alternative character. All selected characters have distance zero.

| Omitted row | Prediction from the other six | Nearest alternative | Horizontal gap at cutoff 105 |
|---|---|---|---:|
| MATTER | first T | second T | 15 px |
| NO JUSTICE NO PEACE | C in JUSTICE | C in PEACE | 131 px |
| STOP KILLING US | first I of KILLING | second I of KILLING | 51 px |
| NOT ONe MORE | N in ONe | N in NOT | 84 px |

The same occurrences win at cutoffs 80 and 130. These omissions test the reproducibility of a known reading. The column was already known when we chose the regions.

## How selective is the word extraction?

- **Nearby physical column.** Read one character to the right within each painted word. Those characters spell LVTELLE and also line up in the actual painting (x = 164–174 at cutoff 105). They return exactly the same seven dictionary entries. The unique-per-row result is therefore insensitive to this shift. BITCOIN remains the readable instruction identifying which neighborhood to examine.
- **Condition on spelling BITCOIN.** There are 16 ways to choose matching character occurrences across the rows before imposing geometry. Four give exactly one substring in every row. The geometry distinguishes ICE from PEACE even though either choice passes this count. The 4/16 is a descriptive control for this puzzle, with uniform weight per occurrence.
- **Choose an arbitrary letter per row instead.** Independent uniform choices among all nonspace character positions give seven single answers with probability 21/325 (6.46%). The rows and extraction rule were already selected, so this is not a discovery p-value.
- **Look for another seven-letter dictionary word down the rows.** Even granting arbitrary horizontal placement, only CERTAIN of the 352 seven-letter entries can be spelled top to bottom. Its T in JUSTICE and A in BRUTALITY sit far apart. Bottom to top there are zero. This test asks what the column itself can spell, a different question from the seven substrings it intersects.

## What the ordering hypothesis predicts

If all seven entries occur in their printed order in a 12-word phrase, BLACK must occur by slot 6. A reading that puts the same occurrence of BLACK in slot 10 conflicts with this model. No assumption of consecutive positions is needed for that bound.

If the previously proposed SUBJECT at 1, TOWER at 3, EYE at 9 and PYRAMID at 11 all hold as well, eight positions remain for seven ordered entries. There are exactly eight layouts. BLACK would be at 2 or 4, ICE at 6 or 7, POLICE at 7 or 8, and ONE at 10 or 12. These are conditional predictions for comparison with independent clues. The four earlier assignments have different evidence grades, and a different phrase length changes the predictions. The [published exclusion summary](../../README.md) records searches under several of these assumptions. Pool membership alone does not establish coverage of the ordered seven.

## Other observations from the original pass

On the pedestal, the l in slavery and place shares the short horizontal foot visible in involuntary. This weakens the capitalization argument for the L in LUN. The underlines beneath 1 and subject remain visible. In the title microtext, three apparent repeated letters at lower-letter joins in a [community transcription](https://github.com/AmirHaz220/puzzle) disappear on inspection. The joins read `only | coins`, `the | mint`, and `we | don't`.

## Reproduce

From the repository root, run `python research/slogan-column/check.py` with Pillow installed. It verifies the original PNG hash and dictionary length, enumerates character choices, and prints omitted-row results, the neighboring column and conditional layout counts. This is a test of artwork and word-list readings. No wallet match has been established.
