# Decision Log

Every important choice goes here. When the professor asks "why did you do that?", the answer should be in this file.

| Date | Decision | Alternatives considered | Why | Evidence |
| --- | --- | --- | --- | --- |
| | Target = positive-review share, games with at least 100 reviews | Estimated owners, Steam rating labels | Real player votes, simple, bounded 0 to 100 | |
| | Developer features use only earlier releases | All releases | Later games don't exist at launch, using them leaks the future | |
| 2026-12-20 | Fix the CSV header by splitting "DiscountDLC count" into two names | Let pandas read it as is | Header has 39 names but rows have 40 values, so later columns shifted | 01 notebook, known games match |
| 2026-12-20 | Drop games released after 2024 | Keep all | 2025 games had less time to get reviews: about 1,100 reached 100 reviews vs about 2,000 in normal years | 02 notebook, section 5 |
| 2026-12-20 | Drop games with no developer or no gameplay genre | Keep them in histories only | Cannot build a history or place them in a genre. Keeps genre math simple. Limitation: experience is slightly undercounted | 02, section 5 |
| 2026-12-20 | Same game under several AppIDs (same name, date and developer): keep the copy with the most reviews | Keep all copies | 68 games, 181 rows, mostly big titles. Copies would be near-duplicate targets and inflate developer experience | 01, section 4; 02, section 5 |
| 2026-12-20 | Use the CSV, not the JSON | Use the JSON | After the header fix all values match the JSON. CSV is smaller. JSON only adds about 27,000 games from 2026, which we exclude anyway | 01, section 2 |
| 2026-12-20 | Developer names: split on commas, lowercase, remove legal suffixes (Inc, LLC, Ltd, Co...) | Split on commas only | Commas appear inside names ("Co., Ltd."), so "Inc." and "Ltd." showed up as top developers | 02, section 6 |
| 2026-12-20 | Multi-developer games count in every listed developer's history; target features come from the first-listed developer | First developer only; average over developers | All listed studios worked on the game, but the first is usually the lead. About 7% of games affected | 02, section 7 |
| 2026-12-20 | Gameplay genres: Action, Adventure, Casual, Simulation, Strategy, RPG, Sports, Racing, Massively Multiplayer | Also drop Casual | Others are business, software or content labels. Casual kept because Steam lists it as a genre, but it is debatable | 02, section 4 |
| 2026-12-20 | Fractional genre counting: a game with k genres adds 1/k to each | Add 1 to each genre | Multi-genre games would count double and shares would not sum to 1 | 02, section 8 |
| 2026-12-20 | "Strictly before" handled by summing per developer and day, then cumsum minus the current day | groupby cumsum with shift(1) | shift lets same-day releases see each other. Checked by brute force and a same-day test | 02, section 8 |
| 2026-12-20 | Past quality uses earlier games with at least 10 reviews | All earlier games | A share from 1 or 2 reviews is noise. Games with fewer reviews still count for experience | 02, section 8 |
| 2026-12-20 | Focus features computed from 1 earlier release; threshold (1, 2 or 3, default 3) applied in Stage 3 | Fix 3 now | Lets Stage 3 compare thresholds without rebuilding features | 02, section 8 |
| 2026-12-20 | Launch-time features listed in feature_groups.json; Achievements, DLC count and screenshots in a separate "snapshot" group | Use all columns | These can grow after launch. Discount, Trading Cards and Family Sharing excluded as post-launch | 02, section 9 |
| 2026-12-20 | Save target games with at least 50 reviews; filter to 100 or 200 in Stage 3 | Save one file per threshold | One file serves all three thresholds | 02, section 10 |

## Open decisions

- [x] Rule for games with several developers
- [x] Rule for standardizing developer names
- [x] Final list of gameplay genres
- [ ] Minimum number of earlier releases for genre focus (compare 1, 2, 3 in Stage 3)
- [ ] Test periods and training start date
- [x] Launch-time columns allowed as features
