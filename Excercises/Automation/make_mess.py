# Creates a messy test folder for the file organizer exercise.
# Run:  python make_mess.py   ->  creates Downloads_test/ with 12 files
from pathlib import Path

FILES = [
    "holiday.jpg", "selfie.PNG", "logo.svg", "banner.gif",          # 4 images
    "cv.pdf", "notes.docx", "budget.xlsx", "readme.txt",            # 4 documents
    "app.py", "index.html",                                         # 2 code
    "notes.xyz", "archive.bin",                                     # 2 other
]

folder = Path("Downloads_test")
folder.mkdir(exist_ok=True)
for name in FILES:
    (folder / name).write_text(f"sample content for {name}\n")
print(f"Created {len(FILES)} files in {folder}/")
