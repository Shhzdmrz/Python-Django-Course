# =============================================================
# File Organizer, FINAL: the same steps, now wrapped in functions
# Safe by default: it only SHOWS the plan. Add --apply to really move files.
#
# Run:
#   python make_mess.py                         -> make a test folder
#   python organizer.py Downloads_test          -> dry run (nothing changes)
#   python organizer.py Downloads_test --apply  -> really move the files
# =============================================================
import argparse
import logging
import os
import shutil

IMAGES = [".jpg", ".jpeg", ".png", ".gif", ".svg"]
DOCUMENTS = [".pdf", ".docx", ".xlsx", ".txt", ".csv"]
CODE = [".py", ".html", ".css", ".js"]


def pick_category(file_name):
    """Return the folder name for a file: Images, Documents, Code or Other."""
    name_parts = os.path.splitext(file_name)
    ending = name_parts[1]
    lower_ending = ending.lower()

    if lower_ending in IMAGES:
        return "Images"
    if lower_ending in DOCUMENTS:
        return "Documents"
    if lower_ending in CODE:
        return "Code"
    return "Other"


def free_name(category_folder, file_name):
    """cv.pdf already there? Return cv_1.pdf, then cv_2.pdf ..."""
    name_parts = os.path.splitext(file_name)
    stem = name_parts[0]
    ending = name_parts[1]

    new_name = file_name
    number = 1
    path = os.path.join(category_folder, new_name)
    while os.path.exists(path):
        new_name = stem + "_" + str(number) + ending
        number = number + 1
        path = os.path.join(category_folder, new_name)

    return new_name


def organize(folder, apply):
    """Go through every file. Move it only if apply is True. Return the counts."""
    counts = {"Images": 0, "Documents": 0, "Code": 0, "Other": 0}

    names = os.listdir(folder)
    names.sort()

    for name in names:
        file_path = os.path.join(folder, name)
        if os.path.isdir(file_path):
            continue

        category = pick_category(name)
        counts[category] = counts[category] + 1

        if not apply:
            print("  plan ", name, "->", category)
            continue

        category_folder = os.path.join(folder, category)
        os.makedirs(category_folder, exist_ok=True)

        new_name = free_name(category_folder, name)
        new_path = os.path.join(category_folder, new_name)
        shutil.move(file_path, new_path)

        logging.info("Moved %s to %s", name, new_path)
        print("  moved", name, "->", category + "/" + new_name)

    return counts


def main():
    parser = argparse.ArgumentParser(description="Sort files into folders by type")
    parser.add_argument("folder", help="the folder to tidy up")
    parser.add_argument("--apply", action="store_true", help="really move the files")
    options = parser.parse_args()

    if not os.path.isdir(options.folder):
        print("Folder not found:", options.folder)
        return

    logging.basicConfig(filename="organizer.log", level=logging.INFO,
                        format="%(asctime)s %(message)s")

    if options.apply:
        print("Moving files:")
    else:
        print("Dry run, nothing will change:")

    counts = organize(options.folder, options.apply)
    print("Summary:", counts)

    if not options.apply:
        print("Happy with the plan? Run again with --apply")


if __name__ == "__main__":
    main()
