# =============================================================
# Week 2, Day 4 SOLUTIONS: NumPy, pandas and Automation (trainer copy)
# pip install numpy pandas openpyxl
# Run: python Solutions.py  and pick an exercise
# =============================================================
import shutil
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd


# ---------- Exercise 1
def marks_numpy():
    scores = np.array([[78, 85, 90, 72], [35, 50, 42, 38], [92, 88, 95, 98]])
    print("Per student:", scores.mean(axis=1).round(1))
    print("Per subject:", scores.mean(axis=0).round(1))
    print("Highest:", scores.max(), "  Below 40:", (scores < 40).sum())
    print("With grace:\n", np.minimum(scores + 5, 100))


# ---------- Exercise 2
def load_sales(path="sales.csv"):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df["total"] = df["qty"] * df["price"]
    return df


def sales_analysis():
    df = load_sales()
    print(f"Total revenue: Rs {df['total'].sum():,}")
    by_city = df.groupby("city")["total"].sum().sort_values(ascending=False)
    print(f"Top city: {by_city.index[0]} (Rs {by_city.iloc[0]:,})")
    qty = df.groupby("product")["qty"].sum().sort_values(ascending=False)
    print(f"Best product: {qty.index[0]} ({qty.iloc[0]} sold)")
    print("Revenue by month:")
    by_month = df.groupby(df["date"].dt.month_name().str[:3], sort=False)["total"].sum()
    for month, value in by_month.items():
        print(f"  {month}  {value:,}")
    by_city.to_frame("revenue").to_excel("sales_summary.xlsx")
    print("Saved sales_summary.xlsx")
    laptops = df[df["product"] == "Laptop"].groupby("city")["qty"].sum()
    print(f"Bonus: most laptops -> {laptops.idxmax()} ({laptops.max()})")


# ---------- Exercise 3
CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg"},
    "Documents": {".pdf", ".docx", ".xlsx", ".txt", ".pptx", ".csv"},
    "Code": {".py", ".html", ".css", ".js", ".json"},
}


def category_for(path):
    ext = path.suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Other"


def organize(folder="Downloads_test", answer=None):
    folder = Path(folder)
    if not folder.is_dir():
        print(f"{folder} not found. Run make_mess.py first.")
        return
    plan = [(f, category_for(f)) for f in sorted(folder.iterdir()) if f.is_file()]
    if not plan:
        print("Nothing to organise.")
        return
    print("Plan (dry run):")
    for f, cat in plan:
        print(f"  {f.name:<14}-> {cat}")
    answer = answer if answer is not None else input(f"Move {len(plan)} files? (yes/no): ")
    if answer.strip().lower() != "yes":
        print("Nothing moved.")
        return
    counts = {}
    for f, cat in plan:
        target = folder / cat
        target.mkdir(exist_ok=True)
        shutil.move(str(f), str(target / f.name))
        counts[cat] = counts.get(cat, 0) + 1
    order = list(CATEGORIES) + ["Other"]
    print("  ".join(f"{cat}: {counts[cat]}" for cat in order if cat in counts))


# ---------- Homework 3
def add_date_to_txt(folder="Downloads_test", apply=False):
    today = date.today().isoformat()
    for f in sorted(Path(folder).rglob("*.txt")):
        new = f.with_name(f"{f.stem}_{today}{f.suffix}")
        print(f"{f.name} -> {new.name}" + ("" if apply else "  (dry run)"))
        if apply:
            f.rename(new)


if __name__ == "__main__":
    runs = {"1": marks_numpy, "2": sales_analysis, "3": organize, "h3": add_date_to_txt}
    runs.get(input("Run which? (1, 2, 3, h3): ").strip().lower(), lambda: print("Unknown choice"))()
