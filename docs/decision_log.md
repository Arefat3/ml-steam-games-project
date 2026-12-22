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
| 2026-12-20 | Freeze the input: record the CSV SHA-256 and save run_info.json (versions, row counts per filter) | Re-download when needed | The public CSV changed (Kaggle v66 has 156,468 rows and a fixed header). Comparing scores across versions mixes data changes with model changes | README, 02 section 11 |
| 2026-12-20 | One loader in src/steam_data.py that repairs only the old header and validates the file | Hard-coded fix in each notebook | A fresh download (v66) crashed at the old header fix. The loader also checks row widths, required columns, unique AppIDs, dates and counts | 01 section 1 |
| 2026-12-20 | Treat 0 reviews as possibly missing data; never turn 0/0 into a rating or fill from recommendations | Fill from Recommendations | Among games with 100+ recommendations, the share with 0 reviews grows from about 0% (2016) to 12.6% (2024) and 54% (2025). Limitation: recent target years lose some games, likely popular ones | 01 section 5 |
| 2026-12-20 | Describe results as prediction across release cohorts using a later snapshot, not a launch-day forecast | Claim launch-day prediction | Earlier games' review counts include reviews written after the target's release, so past_quality is retrospective | 02 section 8 |
| 2026-12-20 | 2024 is the final test year and is not looked at before the final run | Use 2024 for exploration | The first version of the correlation check in notebook 02 included 2024; now restricted to 2023 and earlier. Disclose this | 02 section 10 |
| 2026-12-20 | Developer suffix pattern built from the same list as the suffix set | Separate list and regex | They disagreed on AG, BV and Ltda | 02 section 6 |
| 2026-12-20 | Adopt the review's evaluation plan: main ladder core -> + experience -> + top genre share, judged on identical games with a developer-clustered interval | Original 4-step ladder with past quality in the middle | Past quality uses later reviews, so it should not sit inside the main comparison. Paired per-game errors show the gain and its uncertainty directly | Review p. 5 |
| 2026-12-20 | Main game features = core only (year, month, genres, developer count, age rating, play modes) | All 27 game features | Store fields (price, languages, ports, controller support, description, website) are often changed after launch, and more so for successful games, which can leak the outcome. They become a secondary experiment | 02 section 9 |
| 2026-12-20 | Top genre share is the main focus measure; entropy only as a swap | Use both together | Spearman correlation -0.89, nearly the same information | 02 section 10 |
| 2026-12-20 | Folds: validate 2021, 2022, 2023; test once on 2024 | Random K-fold | Older games train, newer games test. 2024 stays untouched until settings are frozen | feature_groups.json |
| 2026-12-20 | Add has_3_prev and has_past_quality flags | Only impute | Lets models (especially Ridge, which needs imputed values) know when a value is missing | 02 section 8 |
| 2026-12-21 | Expanding-window time split: train on all earlier years, evaluate one year | Random K-fold; fixed-length rolling window | Random splits train on the future. Expanding window uses all past data, like a real forecaster would | 03 section 2 |
| 2026-12-21 | Tune each model on a small grid, scored by validation MAE on all games, averaged over 2021 to 2023 and over the 3 ladder steps | Tune on the with-focus set only; tune per feature set | Neutral towards focus, and one setting per model keeps each pair identical except for the feature | 03 section 4 |
| 2026-12-21 | Widened the forest and boosting grids after the first tuning run | Keep the first grids | First run picked edge values (leaf 20, learning rate 0.03, 31 nodes). After widening: forest leaf 50, boosting 0.03 and 31, both inside the grid. No 2024 score had been printed or looked at | 03 section 4, tuning_results.csv |
| 2026-12-22 | Final code check: notebook 04 compares intervals at full precision and stops if a pair is incomplete, the loader handles short files and missing counts, scikit-learn minimum raised to 1.4 | Leave the code as it was | Rounding before comparing with 0 could hide a sign, and a missing prediction could drop out silently. No model, setting or prediction changed, and all results stayed the same | 04 section 3, src/steam_data.py, README |
| 2026-12-22 | Added a single decision tree as a fifth model | k-NN, SVR, neural network | Covered in the course, easy to explain, and the step between Ridge and the tree ensembles. Added before any 2024 score was looked at | 03 section 3 |
| 2026-12-22 | Widened the tree grid once: final depth 20, leaf 75 | Keep the first grid | First run picked depth 15, the largest value tried. Depth hardly matters beyond 15 | 03 section 4, tuning_results.csv |
| 2026-12-22 | Conclusion: no reliable gain from genre focus. No changes to models after seeing 2024 | Keep tuning or switch the main experiment | No 2024 interval is fully above 0, and validation agrees. A null result is a valid finding | 04 section 7 |
| 2026-12-22 | Rules for judging the result, fixed before any 2024 score was looked at: main result = 2024, eligible games, gain from focus with a 95% interval that resamples developers. Focus helps a model if the interval is fully above 0. Consistent only if most models agree and validation points the same way | Decide after seeing the results | Stops us from picking the model or experiment that looks best | 04, first cell |
| 2026-12-21 | Freeze settings in model_settings.json before predicting 2024; 2024 run once | Re-tune after seeing 2024 | Keeps the test result honest | 03 sections 4 and 7 |
| 2026-12-21 | Ridge: median imputation + standardization in a Pipeline. Forest and boosting use native missing-value support. Boosting without early stopping. Predictions clipped to 0 to 100 | Impute for all models | Pipeline fits preprocessing on the training fold only. Early stopping would take a random slice of training data | 03 section 3 |
| 2026-12-21 | Secondary experiments run on all four years with the frozen settings | Validation years only | Nothing is chosen from them, so scoring 2024 does not bias the main result | 03 section 8 |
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
- [x] Minimum number of earlier releases for genre focus: 3 in the main analysis, 1 and 2 as checks
- [x] Test periods: validate 2021 to 2023, test 2024. Training uses all earlier years
- [x] Launch-time columns allowed as features
