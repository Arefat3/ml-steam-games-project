# Data Dictionary

Two parts:
1. **Raw columns** of `data/raw/games.csv` (the file with SHA-256 `1b48008b...880ad`, 125,855 rows, 40 columns after the header fix).
2. **Model table columns** of `data/processed/model_table.pkl`, built in notebook 02.

**Known at launch** means the value would exist on release day. Columns marked "no" can never be model features for the target game.
% missing counts real `NaN` only. Hidden missing values (like a score of 0 meaning "unknown") are in the notes.

## 1. Raw columns

| Column | Meaning | Type | Example | % missing | Known at launch? | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| AppID | Steam application ID | int | 2539430 | 0 | yes | Unique. One title can still have several AppIDs (68 titles, 181 rows), see notebook 01 |
| Name | Game title | text | Black Dragon Mage Playtest | 0.0 | yes | 61 names lost their double quotes compared with the JSON |
| Release date | Release date | text | Aug 1, 2023 | 0 | yes | Parsed with format `%b %d, %Y`, all rows parse. 1997 to 2026 |
| Estimated owners | Owner range from SteamSpy | text | 0 - 20000 | 0 | no | Result of reception |
| Peak CCU | Peak concurrent players | int | 0 | 0 | no | Result of reception |
| Required age | Minimum age rating | int | 0 | 0 | yes | 99% are 0. Used in core features |
| Price | Price in USD at download time | float | 4.99 | 0 | unsure | Can change after launch. Store feature only |
| Discount | Current discount in % | int | 65 | 0 | no | Today's sale. Merged with DLC count in the old header |
| DLC count | Number of DLCs | int | 0 | 0 | unsure | Grows after launch. Snapshot feature only |
| About the game | Store description | text | Springtime, April: ... | 6.7 | unsure | Can be edited. Used as length (store feature) |
| Supported languages | Interface languages | text (list) | ['English', 'French'] | 0 | unsure | Stored as a list in text. `[]` in 6.7% (hidden missing). Translations are often added later |
| Full audio languages | Voiced languages | text (list) | [] | 0 | unsure | Not used |
| Reviews | Press quotes on the store page | text | "And this is ..." | 90.3 | unsure | Not used |
| Header image | Image URL | text | | 0.1 | yes | Not used |
| Website | Official website | text | | 59.9 | unsure | Used as has_website (store feature) |
| Support url | Support page | text | | 56.1 | unsure | Not used |
| Support email | Support email | text | | 18.0 | unsure | Not used |
| Windows | Runs on Windows | bool | True | 0 | yes | 99.9% True, so not used as a feature |
| Mac | Runs on macOS | bool | False | 0 | unsure | Ports can come later. Store feature |
| Linux | Runs on Linux | bool | False | 0 | unsure | Same as Mac |
| Metacritic score | Critic score | int | 0 | 0 | no | 0 means unknown for 96.6%. Reception measure |
| Metacritic url | Metacritic page | text | | 96.6 | no | Not used |
| User score | User score | int | 0 | 0 | no | 0 for almost all rows. Reception measure |
| Positive | Positive reviews | int | 252 | 0 | no | Builds the target. 0 can hide missing data (notebook 01, section 5) |
| Negative | Negative reviews | int | 3 | 0 | no | Same as Positive |
| Score rank | Score rank | float | 99 | 100.0 | no | Almost empty |
| Achievements | Number of achievements | int | 0 | 0 | unsure | Can be added later. Snapshot feature only |
| Recommendations | Steam recommendations | int | 0 | 0 | no | Used only for the zero-review audit, never as a feature |
| Notes | Content notes | text | | 81.5 | unsure | Not used |
| Average playtime forever | Mean playtime (minutes) | int | 0 | 0 | no | Result of reception |
| Average playtime two weeks | Mean playtime, last 2 weeks | int | 0 | 0 | no | Result of reception |
| Median playtime forever | Median playtime | int | 8 | 0 | no | Result of reception |
| Median playtime two weeks | Median playtime, last 2 weeks | int | 0 | 0 | no | Result of reception |
| Developers | Developer names | text (comma list) | minori | 6.7 | yes | Commas also appear inside names ("Co., Ltd."). Cleaned in notebook 02 |
| Publishers | Publisher names | text | MangaGamer | 7.1 | yes | Not used |
| Categories | Steam features | text (comma list) | Single-player,Steam Cloud | 7.1 | mixed | Play modes used (core). Controller support used (store). Trading Cards and Family Sharing are added later, not used |
| Genres | Steam genres | text (comma list) | Adventure | 6.7 | yes | Only the 9 gameplay genres are used. Indie, Free To Play, Early Access and software labels are not |
| Tags | Player-voted tags | text | Adventure,Visual Novel | 33.8 | no | Voted by players after launch |
| Screenshots | Screenshot URLs | text (comma list) | | 4.8 | unsure | Used as a count (snapshot feature) |
| Movies | Trailer URLs | float | | 100.0 | unsure | Completely empty in this file |

## 2. Model table columns

One row per target game: at least 50 reviews, released up to 2024, with a developer and a gameplay genre. 27,857 rows (20,816 with 100+ reviews).
Feature groups and the evaluation plan are stored in `data/processed/feature_groups.json`.

### Identifiers, target and filters (never features)

| Column | Meaning | Notes |
| --- | --- | --- |
| AppID | Steam ID | |
| Name | Title | |
| developer | First-listed developer, cleaned | Used to group the uncertainty interval by developer |
| release_date | Release date | Used for chronological splits |
| n_reviews | Positive + Negative | Filter only (100 main, 50 and 200 as checks) |
| positive_share | Positive / (Positive + Negative) x 100 | **Target**, 0 to 100 |

### Core game features (main analysis)

| Column | Meaning | Values |
| --- | --- | --- |
| release_year, release_month | From release date | 1997 to 2024, 1 to 12 |
| genre_action ... genre_mmo | 9 gameplay genre flags | 0/1. Action, Adventure, Casual, Simulation, Strategy, RPG, Sports, Racing, Massively Multiplayer |
| n_gameplay_genres | Number of gameplay genres | 1 to 9. Sum of the 9 flags, so do not read Ridge coefficients of the flags as independent effects |
| n_developers | Number of listed developers after cleaning | 1 or more |
| required_age | Age rating | 0 to 21 |
| single_player, multi_player, coop, pvp | Play modes from Categories | 0/1 |

### Developer history (only games released strictly before the target)

| Column | Meaning | Group | Missing when |
| --- | --- | --- | --- |
| n_prev | Observed eligible Steam releases before this game (in this dataset, with a gameplay genre) | experience | never |
| has_history | n_prev > 0 | experience | never |
| has_3_prev | n_prev >= 3 (main threshold for focus) | experience | never |
| top_genre_share | Largest genre weight / n_prev. A game with k genres adds 1/k to each. 0.11 to 1, higher = more focused | focus | n_prev = 0 (set to missing below 3 in the main analysis) |
| genre_entropy | Spread over the 9 genres, scaled 0 (one genre) to 1 (all equally) | focus_alt | n_prev = 0 |
| past_quality | Mean positive share of earlier games with 10+ reviews | review_history | no earlier game with 10+ reviews |
| n_prev_rated | Earlier games with 10+ reviews | review_history | never |
| has_past_quality | past_quality is known | review_history | never |

past_quality and n_prev_rated use review counts from the download date, so they can include reviews written after the target's release. They are a retrospective, secondary experiment.

### Store features (secondary: shown at launch but often changed later)

| Column | Meaning |
| --- | --- |
| price, is_free | Price at download time, and price = 0 |
| mac, linux | Platform support |
| n_languages | Number of supported languages |
| controller_support | Full or partial controller support |
| desc_length | Characters in "About the game" |
| has_website | Website listed |

### Snapshot features (secondary: grow after launch)

| Column | Meaning |
| --- | --- |
| achievements | Number of achievements |
| dlc_count | Number of DLCs |
| n_screenshots | Number of screenshots |

`windows` is in the table but in no group (99.9% of games are 1).
