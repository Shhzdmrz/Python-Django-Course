# File Organizer

Tidies a messy folder: moves every file into Images, Documents, Code or Other.
Safe by default: it only shows the plan until you add --apply.

## Run
```bash
python make_mess.py                          # makes Downloads_test with 12 files
python organizer.py Downloads_test           # dry run, nothing changes
python organizer.py Downloads_test --apply   # really move them
```

- Never overwrites: a second cv.pdf becomes cv_1.pdf
- Every move is written to organizer.log

## Files
| File | What it is |
|---|---|
| make_mess.py | makes a test folder, so we never practise on real files |
| step1_plan.py | only prints where each file would go |
| step2_move.py | really moves files, safely, with a log |
| organizer.py | the final version: same steps as functions, with --apply |
