# folder-organizer

Sorts the files in a folder into sub-folders by type (Images, Documents, Spreadsheets, Archives, Code, Audio, Video, Other). Python 3.8+, standard library only.

## Usage

    python3 organize.py ~/Downloads --dry-run   # preview
    python3 organize.py ~/Downloads             # move the files

## Behaviour

- Only files directly in the folder are moved. Sub-folders and hidden files are left alone.
- Nothing is overwritten: a name clash becomes `name (1).ext`, `name (2).ext`, and so on.
- The category lists are at the top of `organize.py`.

## Tests

    python3 test_organize.py

The tests work in temporary folders. `output.txt` is a test run.
