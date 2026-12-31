# =============================================================
# Makes a messy test folder so we never practise on real files.
# Run:  python make_mess.py   ->  creates Downloads_test with 12 files
# =============================================================
import os

file_names = [
    "holiday.jpg", "selfie.PNG", "logo.svg", "banner.gif",
    "cv.pdf", "notes.docx", "budget.xlsx", "readme.txt",
    "app.py", "index.html",
    "notes.xyz", "archive.bin",
]

os.makedirs("Downloads_test", exist_ok=True)

for name in file_names:
    file_path = os.path.join("Downloads_test", name)
    new_file = open(file_path, "w")
    new_file.write("sample content for " + name)
    new_file.close()

print("Created", len(file_names), "files in Downloads_test")
