# =============================================================
# File Organizer, STEP 1: only LOOK, don't touch anything
# For every file, decide which folder it should go to, and print it.
# Run:  python make_mess.py   then   python step1_plan.py
# =============================================================
import os

folder = "Downloads_test"

# which endings go into which folder
images = [".jpg", ".jpeg", ".png", ".gif", ".svg"]
documents = [".pdf", ".docx", ".xlsx", ".txt", ".csv"]
code = [".py", ".html", ".css", ".js"]

names = os.listdir(folder)
names.sort()                         # A to Z, so the output is always in the same order

for name in names:
    file_path = os.path.join(folder, name)

    # skip folders, we only sort files
    if os.path.isdir(file_path):
        continue

    # "selfie.PNG" -> ("selfie", ".PNG") -> ".PNG" -> ".png"
    name_parts = os.path.splitext(name)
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

    print(name, "->", category)
