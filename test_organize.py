import tempfile
from pathlib import Path
import organize

def make(d, names):
    for n in names:
        (Path(d) / n).write_text("x")

def test_sorts_and_skips():
    with tempfile.TemporaryDirectory() as d:
        make(d, ["a.PNG", "b.pdf", "c.csv", "d.unknown", "e", ".hidden"])
        (Path(d) / "keepme").mkdir()
        organize.organize(d)
        assert (Path(d) / "Images/a.PNG").exists()
        assert (Path(d) / "Documents/b.pdf").exists()
        assert (Path(d) / "Spreadsheets/c.csv").exists()
        assert (Path(d) / "Other/d.unknown").exists()
        assert (Path(d) / "Other/e").exists()
        assert (Path(d) / ".hidden").exists() and (Path(d) / "keepme").is_dir()

def test_no_overwrite_and_dry_run():
    with tempfile.TemporaryDirectory() as d:
        make(d, ["a.txt"])
        (Path(d) / "Documents").mkdir()
        (Path(d) / "Documents/a.txt").write_text("old")
        moves = organize.organize(d, dry_run=True)
        assert (Path(d) / "a.txt").exists() and len(moves) == 1
        organize.organize(d)
        assert (Path(d) / "Documents/a.txt").read_text() == "old"
        assert (Path(d) / "Documents/a (1).txt").exists()

if __name__ == "__main__":
    test_sorts_and_skips(); test_no_overwrite_and_dry_run(); print("tests passed")
