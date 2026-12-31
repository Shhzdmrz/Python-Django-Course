# =============================================================
# API Data Fetcher, STEP 3: read the CSV with pandas, make an Excel report
# Run step1 or step2 first so data/users.csv exists.
# Run:  python step3_excel.py
# =============================================================
import pandas as pd

# ---------- 1. Read the CSV into a table ----------
df = pd.read_csv("data/users.csv")
print("Rows:", len(df))
print(df[["name", "city"]].head())

# ---------- 2. Helper column: the website part of the email ----------
# "Sincere@april.biz"  ->  split at @  ->  ["Sincere", "april.biz"]  ->  take part 1
email_parts = df["email"].str.split("@")
df["email_domain"] = email_parts.str[1]

# ---------- 3. Helper column: the ending of that website ----------
# "april.biz"  ->  split at .  ->  ["april", "biz"]  ->  take part 1
domain_parts = df["email_domain"].str.split(".")
df["ending"] = domain_parts.str[1]
print(df[["name", "email_domain", "ending"]])

# ---------- 4. Count users per ending ----------
users_per_ending = df["ending"].value_counts()
print(users_per_ending)

# ---------- 5. Save both tables into one Excel file, two sheets ----------
excel_file = pd.ExcelWriter("data/users_report.xlsx")
df.to_excel(excel_file, sheet_name="users", index=False)
users_per_ending.to_excel(excel_file, sheet_name="by_ending")
excel_file.close()
print("Saved data/users_report.xlsx")
