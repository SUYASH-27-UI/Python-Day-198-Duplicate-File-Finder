# Python-Day-198-Duplicate-File-Finder
# Python Day 198 – Duplicate File Finder

## Description
A Python project that scans a folder and identifies duplicate files using SHA-256 hashing.

## Features
- Scans folders and subfolders.
- Calculates SHA-256 hashes.
- Groups files with identical content.
- Generates a CSV duplicate report.
- Handles inaccessible files.
- Does not delete any files.

## Technologies
- Python
- hashlib
- os
- csv
- collections

## How to Run
```bash
python duplicate_finder.py
```

Enter the folder path when prompted.

## Output
Generates `duplicate_report.csv` containing duplicate file paths and their hashes.

## Learning Outcomes
- File handling
- Cryptographic hashing
- Directory traversal
- Data grouping
- CSV report generation
