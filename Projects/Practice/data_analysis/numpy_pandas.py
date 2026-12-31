from pathlib import Path
import shutil

# Run make_mess.py to create a messy test folder
# Sort files into Images, Documents, Code and Other
# Decide by extension (.jpg, .pdf, .py ...)
# Dry run by default; move only when the user types yes
# Print a summary: how many files went where

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".docx", ".xlsx", ".txt", ".pptx", ".csv"],
    "Code": [".py", ".html", ".css", ".js", ".json"],
}

def get_category(file_path):
    ext = file_path.suffix.lower()

    for folder_name, extensions in CATEGORIES.items():
        if ext in extensions:
            return folder_name
    
    return "Other" 

folder = Path("Downloads_test")

if(not folder.is_dir()):
    print("Downloads_test not found. Run make_mess.py first.")
else:
    # Step A: Make a plan (list of files and their target folders)
    plan = []
    for item in (folder.iterdir()):
        if item.is_file():
            category = get_category(item)
            plan.append((item, category))

    if len(plan) == 0:
        print("nothing to organize.")
    else:
        print("=== DRY RUN (Preview Only) ===")
        for file_path, category in plan:
            print(f"  {file_path.name}  -->  {category}")

        # Step C: Ask permission before touching any files
        answer = input(f"\nMove {len(plan)} files? (yes/no): ")

        if answer.strip().lower() != "yes":
            print("Cancelled. Nothing was moved.")
        else:
            counts = {"Images": 0, "Documents": 0, "Code": 0, "Other": 0}
            for file_path, category in plan:
                target_folder = folder / category
                target_folder.mkdir(exist_ok=True)  # Create folder if missing

                destination = target_folder / file_path.name
                shutil.move(file_path, destination)

                counts[category] = counts[category] + 1

            print("\nDone! Summary:")
            for category, total in counts.items():
                if total > 0:
                    print(f"  {category}: {total}")

# import pandas as pd
# import numpy as np

# Exercise 2: Sales analysis
# Load sales.csv and add a total column
# Total revenue, and revenue per city
# Best-selling product by quantity
# Revenue per month (hint: pd.to_datetime)
# Save a per-city summary to sales_summary.xlsx

# def load_sales():
#     dataframe = pd.read_csv("sales.csv")
#     dataframe["total"] = dataframe["qty"] * dataframe["price"]
#     dataframe["date"] = pd.to_datetime(dataframe["date"])
#     dataframe["month"] = dataframe["date"].dt.month_name()
#     return dataframe

# def sales_analysis():
#     df = load_sales()
#     total_revenue = df["total"].sum()
#     print(f'Total revenue: {total_revenue:,}')

#     city_sales = df.groupby("city")["total"].sum()
#     print(f'Top city: {city_sales.idxmax()} (Rs {city_sales.max():,})')

#     best_product = df.groupby("product")["qty"].sum()
#     print(f'Best product: {best_product.idxmax()} ({best_product.max():,} sold)')

#     print('Revenue by month:')
#     revenue_by_month = df.groupby("month", sort=False)["total"].max()
#     print(revenue_by_month)

#     # city_sales.to_excel("sales_summary.xlsx")

#     laptop_df = df[df["product"] == "Laptop"]
#     laptop_by_city = laptop_df.groupby("city")["qty"].sum()
#     print(f"\nMost laptops: {laptop_by_city.idxmax()} ({laptop_by_city.max()})")

# sales_analysis()





# Exercise 1: Class marks with NumPy
# Array of 3 students x 4 subjects
# Average per student and per subject
# Highest mark in the whole table
# How many marks are below 40?
# Bonus: add 5 grace marks, capped at 100 (np.minimum)
#solution
# scores = np.array([
#   [78, 85, 90, 72],#ali
#   [35, 50, 42, 38],#sara
#   [92, 88, 95, 98]])#adeel

# print(scores.shape)
# print(f'Per student: {scores.mean(axis=1).round(1)}')#student
# print(f'Per subject: {scores.mean(axis=0).round(1)}')#subjects
# print(f'Highest: {scores.max()}')
# print(f'Below 40: {(scores < 40).sum()}')
# print(f'Grace row 1: {np.minimum(scores + 5, 100)[0]}')
