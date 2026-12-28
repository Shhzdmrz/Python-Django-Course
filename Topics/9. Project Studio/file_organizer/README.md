# File Automation Script

Sorts the files in a folder into `Images`, `Documents`, `Code`, `Archives` and `Other`.
Safe by default: it shows the plan and changes nothing until you add `--apply`.

## Usage
```
python make_mess.py                          # create a test folder with 12 files
python organizer.py Downloads_test           # dry run: see the plan
python organizer.py Downloads_test --apply   # move the files
```
Every move is logged to `organizer.log`. If a file with the same name already exists
in the target folder, the new one is saved as `name_1.ext` instead of overwriting.

## Customise
Edit `categories.py` to add folders or extensions.

## What I learned
- `pathlib` and `shutil` for working with files safely
- Dry runs, logging and never deleting
- `argparse` for real command-line options
