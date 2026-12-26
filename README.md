# Non-ASCII Character Finder

A small Python script that finds special (non-ASCII) characters, such as `é`, `ü` and `€`, in CSV and TXT files.

Some systems can't read these characters. This script shows where they are, so they can be fixed before the files are sent to vendors or clients.

## Requirements

- Python 3.7 or later
- No extra packages

## How to use

1. Download or clone this repository.
2. Create a folder named `files` next to the script.
3. Put your files in it:
   - `.csv` files must be comma-separated
   - `.txt` files must be pipe-separated (`|`)
4. Open a terminal in the project folder and run:

   ```
   py special_character_finder.py
   ```

   On Mac or Linux, use `python3` instead of `py`.

The script only reads your files. It never changes them.

## Example output

```
===files\customers.csv===
Line number:2
Column name:name
Value:Café
Special character:é

Line number:2
Column name:price
Value:€5
Special character:€
Total special characters found:2
```

## Known limitations

- The first row is treated as the header and isn't checked.
- Characters that act as line breaks, such as U+2028, aren't detected.
- The script stops with an error if a special character is in a row's extra column, beyond the last header.

## Privacy

The `files` folder is listed in `.gitignore`, so the files you check aren't uploaded to GitHub.

## Author

Jorge Chavez