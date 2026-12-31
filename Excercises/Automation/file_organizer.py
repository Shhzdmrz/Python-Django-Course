from pathlib import Path
import shutil

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".docx", ".xlsx", ".txt", ".pptx", ".csv"],
    "Code": [".py", ".html", ".css", ".js", ".json"],
}

# 1. Run make_mess.py first: it creates Downloads_test/ with 12 files
# 2. Map extensions to folders: Images, Documents, Code, everything else -> Other
# 3. DRY RUN first: print the plan (file -> folder)
# 4. Ask "Move 12 files? (yes/no)" and only move on yes (shutil.move)
# 5. Print a summary: Images: 4  Documents: 4  Code: 2  Other: 2
# Tip: run make_mess.py again any time to reset the mess

def get_category(file_path):
    ext = file_path.suffix.lower()
    for folder_name, extensions in CATEGORIES.items():
        if ext in extensions:
            return folder_name
    return "Other"
def arrange_file():
    folder = Path("Downloads_test")
    if(not folder.is_dir()):
        print(f'Path {folder} does not exist. Run make_messy.py to create.')
    else:
        plan = []
        for item in folder.iterdir():
            if(item.is_file()):
                category = get_category(item)
                filename = item.name
                plan.append((filename, category))

        if len(plan) == 0:
            print('There is no file to organize.')
        else:
            for item in plan:
                print(f'File {item[0]} -> Folder {item[1]}')
            user_decision = input("Do you want to proceed to organize file. yes/no: ")
            if user_decision != "yes":
                print("No file organized.")
            else:
                log = {"Images": 0, "Document": 0, "Code": 0, "Other": 0}
                for file_path, category in plan:
                    log[category] = log[category] + 1 
                    category_folder = folder / category
                    category_folder.mkdir(exist_ok=True)
                    target_folder = category / file_path
                    destination = folder / target_folder
                    # print(destination)
                    shutil.move(folder / file_path, destination)
                    print(log)

arrange_file()