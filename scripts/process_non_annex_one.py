# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "openpyxl>=3.1.5",
#     "pandas>=3.1.2",
# ]
# ///


import re
import warnings
from pathlib import Path

import pandas as pd
from options import categories_annex_one, parties_non_annex_one, species_non_annex_one

ROOT = Path(__file__).parents[1]


def sort_ghg_files(paths: list[Path]) -> list[Path]:
    """Sorts path objects by filename:

    1. 'Totals' / 'Total GHGs' first
    2. Alphanumeric hierarchical codes (e.g., 1.A.ii, 2.B),
       'Information Item' after 1.C
    3. Memo items
    4. Any remaining non-matching items
    """

    def sort_key(path: Path) -> tuple:
        s = path.stem.strip().split(" - ", maxsplit=1)[1]

        # 1. "Totals" / "Total GHGs" come first (group 0)
        if s.startswith("Totals"):
            return (0, (), s)

        if s.startswith("Total GHG emissions"):
            return (1, (), s)

        if s.startswith("Information item"):
            info_tokens = ((0, 1, ""), (1, 0, "C"), (2, 0, ""))
            return (2, info_tokens, s)

        # Prefixes (e.g., 1.A.ii, 2.B)
        match = re.match(
            r"^([0-9A-Za-z]+(?:\.[0-9A-Za-z]+)*)(?:\.(?=\s|$)|\s|$)\s*(.*)", s
        )
        if match:
            prefix, rest = match.groups()
            tokens = []
            for part in prefix.split("."):
                if part.isdigit():
                    tokens.append((0, int(part), ""))
                else:
                    tokens.append((1, 0, part))
            return (2, tuple(tokens), rest)

        if s.startswith("Memo Items"):
            return (3, (), s)

        # Fallback
        return (4, (), s)

    return sorted(paths, key=sort_key)


df_parties = []
for party in parties_non_annex_one:
    print(party)
    dfs = []
    for specie in species_non_annex_one:
        print(specie)
        files = sorted(
            (ROOT / f"archive/non-annex-one/{party}").glob(f"* - {specie}.xlsx")
        )

        categories_annex_one = [
            re.sub(r"^\.+", "", cat) for cat in categories_annex_one
        ]

        for f in sort_ghg_files(files):
            # print(f.name)
            with warnings.catch_warnings():
                warnings.filterwarnings(
                    "ignore",
                    category=UserWarning,
                    module=re.escape("openpyxl.styles.stylesheet"),
                )
                df_category = pd.read_excel(
                    f, header=0, skiprows=[1], keep_default_na=False
                )
            df_category = df_category.rename(columns={"slot_label": "Category"})

            if specie in ["CO₂", "CH₄", "N₂O", "NF₃", "SF₆"]:
                assert "unitto is Gg\n" in df_category.Category.iloc[-1]
                unit = "Gg"
            else:
                assert "unitto is Gg CO₂ equivalent" in df_category.Category.iloc[-1]
                unit = "Gg CO₂ equivalent"

            # Parent category
            match = re.search(
                r"display_label_unique is (.*)", df_category.Category.iloc[-1]
            )

            # print(df_category)
            mask = (df_category == "").all(axis=1)

            if mask.any():
                df_category = df_category.iloc[: mask.to_numpy().argmax()]

            cols = list(df_category.columns)
            if cols[-1].startswith("Last Reported Year") or cols[-1].startswith(
                "Last Inventory Year"
            ):
                cols[-1] = cols[-1][-5:-1]
            df_category.columns = cols

            df_category["Party"] = party
            df_category["Gas"] = specie
            df_category["Unit"] = unit

            if match:
                # Strip leading dots from category name
                df_category["Parent Category"] = re.sub(r"^\.+", "", match.group(1))

            dfs.append(df_category)

    df = pd.concat(dfs, ignore_index=True)
    df = df.drop_duplicates(subset=df.columns.difference(["Parent Category"]))

    print(df)
    df_parties.append(df)

output_dir = ROOT / "data"
output_dir.mkdir(parents=True, exist_ok=True)

df_parties = pd.concat(df_parties)
df_parties = df_parties.set_index(
    ["Party", "Parent Category", "Category", "Gas", "Unit"]
)

df_parties.to_csv(output_dir / "detailed-data-by-country-non-annex-one.csv")
