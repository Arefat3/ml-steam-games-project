"""Load the FronkonGames Steam CSV safely, whichever version of the file is used.

Older versions have a broken header: "Discount" and "DLC count" are merged into one name,
so the header has one name fewer than each row. Newer versions (Kaggle v66) fixed this.
"""
import csv
import hashlib
from pathlib import Path

import pandas as pd

LEGACY_MERGED_NAME = "DiscountDLC count"

# columns the project needs; loading stops with a clear error if any is missing
REQUIRED = [
    "AppID", "Name", "Release date", "Price", "Required age", "DLC count",
    "Positive", "Negative", "Recommendations", "Achievements",
    "Windows", "Mac", "Linux", "Supported languages", "About the game", "Website",
    "Developers", "Publishers", "Genres", "Categories", "Screenshots",
]
COUNT_COLUMNS = ["Positive", "Negative", "Recommendations", "Achievements", "DLC count"]


def sha256(path):
    """Checksum of a file, so we can tell exactly which data version was used."""
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fix_header(header):
    """Return the corrected column names, or the header unchanged if it is already fine."""
    if LEGACY_MERGED_NAME in header:
        i = header.index(LEGACY_MERGED_NAME)
        return header[:i] + ["Discount", "DLC count"] + header[i + 1:]
    return header


def load_games(path):
    """Read the CSV, repair the legacy header if needed, and check the result."""
    path = Path(path)
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        first_rows = [next(reader) for _ in range(1000)]

    columns = fix_header(header)

    # every row must have exactly one value per column name, otherwise columns would shift
    widths = {len(row) for row in first_rows}
    if widths != {len(columns)}:
        raise ValueError(f"Unknown layout: {len(columns)} column names but rows have {sorted(widths)} values")

    missing = [c for c in REQUIRED if c not in columns]
    if missing:
        raise ValueError(f"Unknown layout: required columns not found: {missing}")

    df = pd.read_csv(path, names=columns, skiprows=1, encoding="utf-8")

    if not df["AppID"].is_unique:
        raise ValueError("AppID is not unique")
    dates = pd.to_datetime(df["Release date"], format="%b %d, %Y", errors="coerce")
    if dates.isna().any():
        raise ValueError(f"{dates.isna().sum()} release dates do not parse as 'Mon D, YYYY'")
    negative = [c for c in COUNT_COLUMNS if (df[c] < 0).any()]
    if negative:
        raise ValueError(f"Negative values in count columns: {negative}")

    return df
