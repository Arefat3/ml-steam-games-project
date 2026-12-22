# Does a Developer's Genre Focus Matter?

Predicting Steam game reception with developer history. Project for Introduction to Machine Learning at the International University of Sarajevo.

## The question

Can a developer's earlier releases, and especially how focused they are on a few genres, help predict how positively players receive its next Steam game?

- **Task:** supervised regression
- **Target:** positive-review share = positive reviews / (positive + negative reviews) x 100
- **Target games:** games with at least 100 reviews
- **Key rule:** developer features use only games released before the target game

## Dataset

Steam Games Dataset by FronkonGames on Kaggle:
https://www.kaggle.com/datasets/fronkongames/steam-games-dataset

- Version date: 28.11.2026.
- Download date: 28.11.2026.
- Rows and columns: 125,855 games, 40 columns (CSV, after fixing the merged "DiscountDLC count" header)
- Release dates: June 1997 to December 2026
- Games with at least 100 reviews: 22,804 before cleaning, 20,816 after cleaning (4,624 of them with 3+ earlier releases by the same developer)
- CSV SHA-256: `1b48008b01a799d82385d6e66ba0cb65dd477b6aa4b6c2ec8c443025ab6880ad`

The data is **not** stored in this repository because it is too large for GitHub. Download it from Kaggle and put the CSV in `data/raw/`.

**The public dataset changes over time.** Newer Kaggle versions have more games and a fixed header, so results will differ slightly.
The loader (`src/steam_data.py`) reads both layouts, but to reproduce the exact numbers you need the file with the checksum above.
Notebook 02 saves the checksum, package versions and row counts after each filter to `data/processed/run_info.json`.

Files in `data/raw/`:

- `games.csv` (required)
- `games.json` (optional, about 1 GB). Notebook 01 only uses it to check that the fixed CSV header is correct, and skips that check if the file is missing.

## Setup

1. Clone the repository.
2. Create a virtual environment and install the packages:
   ```
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Download the dataset from Kaggle and place the CSV in `data/raw/`. Do not rename it.
4. Open the notebooks with Jupyter or VS Code.

### Package versions

`requirements.txt` lists the minimum versions. scikit-learn must be at least 1.4, because our Random Forest relies on its built-in handling of missing values.

Notebook 02 recorded these versions in `run_info.json` when it built the model table on 20.12.2026.:

| Python | pandas | NumPy | scikit-learn |
| --- | --- | --- | --- |
| 3.12.2 | 3.1.1 | 2.5.5 | 1.9.1 |

To match them, use Python 3.12 and run `pip install pandas==3.1.1 numpy==2.5.5 scikit-learn==1.9.1` after step 2.
Notebooks 03 and 04 do not record their package versions. On 22.12.2026. the computer we used still had the versions above, plus matplotlib 3.11.2.
Other versions may give slightly different numbers or fail to open our saved `.pkl` files.

### Running the notebooks

- Run them from the `notebooks/` folder, because the paths start with `../data/`.
- Run them in order: 01, 02, 03, 04. Notebook 02 writes the model table, 03 trains the models and writes `predictions.pkl`, and 04 only analyses that file.
- To run 04 alone, you need our `data/processed/predictions.pkl`. It is not in git, so ask us for it or create it with 02 and 03.
- Check the CSV checksum above first. With a different file, 02 and 03 replace the saved results with different numbers, so keep a copy of `data/processed/`.

## Folder structure

```
data/
  raw/          original Kaggle file, never edited, not in git
  processed/    cleaned versions, not in git
notebooks/      one notebook per stage
src/            reusable functions (loading, cleaning) once they stabilize
reports/
  figures/      saved charts for the report and slides
docs/
  decision_log.md     every decision and why
  data_dictionary.md  what each column means
```

## Working rules

- **Never edit the raw file.** Save cleaned data to `data/processed/`.
- **One notebook per stage,** named like `01_load_validate.ipynb`, `02_eda.ipynb`.
- **Restart and run all** before committing a notebook, so the outputs match the code.
- **Small commits** with clear messages, such as "Add review count distribution".
- **Log decisions** in `docs/decision_log.md`: what, the alternatives and why.

## Stages

- [x] Stage 1: load, validate and explore the data
- [x] Stage 2: clean data, define the target, build developer-history features
- [x] Stage 3: chronological splits, baseline and models (Ridge, Decision Tree, Random Forest, Gradient Boosting)
- [x] Stage 4: evaluation, model ladder comparison, interpretation
- [ ] Stage 5: report and final presentation
