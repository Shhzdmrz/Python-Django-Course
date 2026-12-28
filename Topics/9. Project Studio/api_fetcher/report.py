"""Build an Excel summary with pandas."""
from pathlib import Path

import pandas as pd


def excel_summary(rows, path):
    df = pd.DataFrame(rows)
    path = Path(path)
    with pd.ExcelWriter(path) as xl:
        df.to_excel(xl, sheet_name="users", index=False)
        df["city"].value_counts().rename("users").to_frame().to_excel(xl, sheet_name="by_city")
    return path
