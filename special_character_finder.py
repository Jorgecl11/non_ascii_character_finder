"""
Special Character Finder

Finds special (non-ASCII) characters in CSV and TXT files, so they can be
fixed before the files are sent to vendors or clients whose systems may
not support them.

Usage: put files in the "files" folder, then run:
    py special_character_finder.py

Created by Jorge Chavez
December 26, 2026
"""


import csv
import glob


def check_file(filename):
    try:
        with open(filename, encoding="utf-8") as f:
            text =f.read()

    except UnicodeDecodeError:
        with open(filename, encoding="cp1252") as f:
            text = f.read()

    #read file delimeters, csv use commas, txt filse use pipes.
    if filename.endswith(".csv"):
        delimeter = ","
    else:
        delimeter = "|"

    special_char_found = 0
    headers = []
    print(f"==={filename}===")
    for line_number, row in enumerate(csv.reader(text.splitlines(), delimiter=delimeter), start=1):
        if line_number == 1:
            headers = row
            continue
        for column_number, value in enumerate(row, start=1):
            for char in value:
                if not char.isascii():
                    special_char_found += 1
                    if special_char_found > 1:
                        print()
                    column_name = headers[column_number - 1]
                    print(f"Line number:{line_number}\nColumn name:{column_name}\nValue:{value}\nSpecial character:{char}")
    if special_char_found == 0:
        print("No special characters found.\n")
    else:
        print(f"Total special characters found:{special_char_found}\n")

files = []
for pattern in ["files/*.csv", "files/*.txt"]:
    files += glob.glob(pattern)
for file in  files:
    check_file(file)