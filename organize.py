"""Sort the files in a folder into sub-folders by type.
Usage: python3 organize.py FOLDER [--dry-run]
Files are moved into Images, Documents, Spreadsheets, Archives, Code, Audio, Video or Other.
Existing files are never overwritten: a clash gets a numeric suffix. Sub-folders are left alone."""
import argparse, shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".rtf", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Archives": {".zip", ".tar", ".gz", ".7z", ".rar"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".sh"},
    "Audio": {".mp3", ".wav", ".flac", ".m4a"},
    "Video": {".mp4", ".mkv", ".mov", ".avi"},
}

def category(path):
    ext = path.suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Other"

def free_name(dest):
    if not dest.exists():
        return dest
    i = 1
    while True:
        cand = dest.with_name(f"{dest.stem} ({i}){dest.suffix}")
        if not cand.exists():
            return cand
        i += 1

def organize(folder, dry_run=False):
    folder = Path(folder)
    moves = []
    for f in sorted(folder.iterdir()):
        if not f.is_file() or f.name.startswith("."):
            continue
        target = free_name(folder / category(f) / f.name)
        moves.append((f, target))
        if not dry_run:
            target.parent.mkdir(exist_ok=True)
            shutil.move(str(f), str(target))
    return moves

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    for src, dst in organize(a.folder, a.dry_run):
        print(f"{'would move' if a.dry_run else 'moved'}: {src.name} -> {dst.parent.name}/{dst.name}")
