"""File Automation Script: sort a folder's files into subfolders by type.

Safe by default: shows a plan (dry run) and changes nothing unless you pass --apply.

Usage:
    python make_mess.py                         # create a test folder first
    python organizer.py Downloads_test          # dry run
    python organizer.py Downloads_test --apply  # really move files
"""
import argparse
import logging
import shutil
import sys
from pathlib import Path

from categories import CATEGORIES, OTHER


class Organizer:
    def __init__(self, folder):
        self.folder = Path(folder)

    @staticmethod
    def category_for(path):
        ext = path.suffix.lower()
        for name, exts in CATEGORIES.items():
            if ext in exts:
                return name
        return OTHER

    def plan(self):
        """List of (file, category) for every file directly inside the folder."""
        return [(f, self.category_for(f)) for f in sorted(self.folder.iterdir()) if f.is_file()]

    @staticmethod
    def free_name(target):
        """cv.pdf exists? Use cv_1.pdf, then cv_2.pdf ..."""
        if not target.exists():
            return target
        n = 1
        while True:
            candidate = target.with_name(f"{target.stem}_{n}{target.suffix}")
            if not candidate.exists():
                return candidate
            n += 1

    def run(self, apply=False):
        moves = self.plan()
        counts = {}
        for f, cat in moves:
            dest_dir = self.folder / cat
            dest = self.free_name(dest_dir / f.name)
            counts[cat] = counts.get(cat, 0) + 1
            if apply:
                dest_dir.mkdir(exist_ok=True)
                shutil.move(str(f), str(dest))
                logging.info("Moved %s -> %s", f.name, dest.relative_to(self.folder))
                print(f"  moved  {f.name:<16}-> {cat}/{dest.name}")
            else:
                print(f"  plan   {f.name:<16}-> {cat}/")
        return counts


def main(argv=None):
    p = argparse.ArgumentParser(description="Sort files into folders by type")
    p.add_argument("folder", help="folder to organise")
    p.add_argument("--apply", action="store_true", help="really move files (default is a dry run)")
    p.add_argument("--log", default="organizer.log", help="log file")
    args = p.parse_args(argv)

    logging.basicConfig(filename=args.log, level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s")
    org = Organizer(args.folder)
    if not org.folder.is_dir():
        print(f"Folder not found: {org.folder}")
        return 1

    print("Moving files:" if args.apply else "Dry run (nothing will change):")
    counts = org.run(apply=args.apply)
    if not counts:
        print("Nothing to organise.")
        return 0
    summary = "  ".join(f"{cat}: {n}" for cat, n in counts.items())
    print(("Done. " if args.apply else "Would move: ") + summary)
    if not args.apply:
        print("Run again with --apply to move the files.")
    else:
        logging.info("Summary: %s", summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
