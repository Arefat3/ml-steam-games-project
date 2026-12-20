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

- Version date: [28.11.2026.]
- Download date: [28.11.2026.]
- Rows and columns: 125,855 games, 40 columns (CSV, after fixing the merged "DiscountDLC count" header)
- Release dates: June 1997 to December 2026
- Games with at least 100 reviews: 22,804

The data is **not** stored in this repository because it is too large for GitHub. Download it from Kaggle and put the CSV in `data/raw/`.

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

- [ ] Stage 1: load, validate and explore the data
- [ ] Stage 2: clean data, define the target, build developer-history features
- [ ] Stage 3: chronological splits, baseline and models (Ridge, Random Forest, Gradient Boosting)
- [ ] Stage 4: evaluation, model ladder comparison, interpretation
- [ ] Stage 5: report and final presentation
