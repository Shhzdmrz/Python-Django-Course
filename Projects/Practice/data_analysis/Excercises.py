# =============================================================
# Week 2, Day 4 Exercises: NumPy, pandas and Automation
# Python Backend Engineering with Django  |  Trainer: Hafiz Shahzad
# Setup (inside your venv):  pip install numpy pandas openpyxl
# Files in this folder: sales.csv, make_mess.py
# =============================================================

# -------------------------------------------------------------
# Exercise 1: Class marks with NumPy  (15 min)  ->  marks_np.py
# -------------------------------------------------------------
# scores = np.array([
#     [78, 85, 90, 72],
#     [35, 50, 42, 38],
#     [92, 88, 95, 98]])
# Print: average per student, average per subject (round to 1 decimal),
#        the highest mark, how many marks are below 40
# Expected: [81.2 41.2 93.2]  [68.3 74.3 75.7 69.3]  98  2
# Bonus: add 5 grace marks, capped at 100 (np.minimum)
#
# import numpy as np




# -------------------------------------------------------------
# Exercise 2: Sales analysis  (25 min)  ->  sales_analysis.py
# -------------------------------------------------------------
# 1. Load sales.csv, add column total = qty * price
# 2. Total revenue                      (Rs 4,722,400)
# 3. Revenue per city, highest first    (Islamabad first)
# 4. Best-selling product by quantity   (Headphones, 95)
# 5. Revenue per month                  (hint: pd.to_datetime, .dt.month)
# 6. Save the per-city summary to sales_summary.xlsx
# Bonus: which city bought the most laptops?
#
# import pandas as pd

# def get_sales():
#     dataframe = pd.read_csv("sales.csv")
#     dataframe["total"] = dataframe["qty"] * dataframe["price"]
#     dataframe["date"] = pd.to_datetime(dataframe["date"])
#     dataframe["month"] = dataframe["date"].dt.month_name()
#     return dataframe

# def get_analysis():
#     df = get_sales()

#     # total sales revenue
#     total_revenue = df["total"].sum()
#     print(f'Total revenue: Rs {total_revenue:,}')

#     # total top city sales revenue
#     top_city = df.groupby("city")["total"].sum()
#     print(f'Top city: {top_city.idxmax()} (Rs {(top_city.max()):,})')

#     # top product by quantity
#     top_product = df.groupby("product")["qty"].sum()
#     print(f'Best product: {top_product.idxmax()} ({top_product.max()} sold)')

#     #revenue by month
#     print('Revenue by month:')
#     revenue_by_month = df.groupby("month", sort=False)["total"].sum()
#     for idx, ite in revenue_by_month.items():
#         print(f'{idx[:3]} {ite:,}')

#     revenue_by_month.to_excel("sales summary by month.xlsx")
#     top_city.to_excel("sales_summary.xlsx")

#     # top city to buy laptop
#     df_laptop = df[df["product"] == "Laptop"]
#     top_city_laptop = df_laptop.groupby("city")["qty"].sum()
#     print(f'Top city to buy laptop: {top_city_laptop.idxmax()} ({top_city_laptop.max()} sold)')

# get_analysis()


# -------------------------------------------------------------
# Exercise 3: File organizer  (30 min)  ->  organizer.py
# -------------------------------------------------------------
# 1. Run make_mess.py first: it creates Downloads_test/ with 12 files
# 2. Map extensions to folders: Images, Documents, Code, everything else -> Other
# 3. DRY RUN first: print the plan (file -> folder)
# 4. Ask "Move 12 files? (yes/no)" and only move on yes (shutil.move)
# 5. Print a summary: Images: 4  Documents: 4  Code: 2  Other: 2
# Tip: run make_mess.py again any time to reset the mess






# =============================================================
# HOMEWORK
# =============================================================
# H1 Load yesterday's users.csv with pandas, count users per city, save to Excel
# H2 From sales.csv: which city bought the most laptops, and in which month?
# H3 Script that adds today's date to every .txt file name in a test folder
#    (dry run first!)  notes.txt -> notes_2026-12-21.txt
