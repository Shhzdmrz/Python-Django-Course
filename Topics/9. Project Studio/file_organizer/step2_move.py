# =============================================================
# File Organizer, STEP 2: really move the files, safely
#   - never overwrite: if cv.pdf is already there, save as cv_1.pdf
#   - write every move into organizer.log
#   - count how many files went into each folder
# Run:  python make_mess.py   then   python step2_move.py
# =============================================================
import logging
import os
import shutil

logging.basicConfig(filename="organizer.log", level=logging.INFO,
                    format="%(asctime)s %(message)s")

folder = "Downloads_test"

images = [".jpg", ".jpeg", ".png", ".gif", ".svg"]
documents = [".pdf", ".docx", ".xlsx", ".txt", ".csv"]
code = [".py", ".html", ".css", ".js"]

counts = {"Images": 0, "Documents": 0, "Code": 0, "Other": 0}

names = os.listdir(folder)
names.sort()                         # A to Z, so the output is always in the same order

for name in names:
    file_path = os.path.join(folder, name)
    if os.path.isdir(file_path):
        continue

    # ---------- 1. pick the folder ----------
    name_parts = os.path.splitext(name)
    stem = name_parts[0]
    ending = name_parts[1]
    lower_ending = ending.lower()

    if lower_ending in images:
        category = "Images"
    elif lower_ending in documents:
        category = "Documents"
    elif lower_ending in code:
        category = "Code"
    else:
        category = "Other"

    # ---------- 2. make the folder if it isn't there ----------
    category_folder = os.path.join(folder, category)
    os.makedirs(category_folder, exist_ok=True)

    # ---------- 3. find a free name: cv.pdf, cv_1.pdf, cv_2.pdf ... ----------
    new_name = name
    number = 1
    path = os.path.join(category_folder, new_name)
    while os.path.exists(path):
        new_name = stem + "_" + str(number) + ending
        number = number + 1
        path = os.path.join(category_folder, new_name)

    # ---------- 4. move it, write it down, count it ----------
    new_path = os.path.join(category_folder, new_name)
    shutil.move(file_path, new_path)
    logging.info("Moved %s to %s", name, new_path)
    counts[category] = counts[category] + 1
    print("moved", name, "->", category)

print("Summary:", counts)
