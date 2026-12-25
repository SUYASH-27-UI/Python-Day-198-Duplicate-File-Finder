import os
import hashlib
import csv
import sys
from collections import defaultdict


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (OSError, PermissionError):
        print(f"Cannot read: {file_path}")
        return None


def find_duplicates(folder):
    hash_groups = defaultdict(list)

    for root, directories, files in os.walk(folder):
        for filename in files:
            path = os.path.join(root, filename)
            file_hash = calculate_hash(path)

            if file_hash:
                hash_groups[file_hash].append(path)

    duplicates = {
        file_hash: paths
        for file_hash, paths in hash_groups.items()
        if len(paths) > 1
    }

    return duplicates


def save_report(duplicates):
    with open("duplicate_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["File Hash", "Duplicate File Path"])

        for file_hash, paths in duplicates.items():
            for path in paths:
                writer.writerow([file_hash, path])


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else input(
        "Enter folder path: "
    ).strip()

    if not os.path.isdir(folder):
        print("Invalid folder path.")
        return

    print("\nScanning files...")

    duplicates = find_duplicates(folder)

    if duplicates:
        print("\nDuplicate files found:")

        for paths in duplicates.values():
            print("\nDuplicate group:")

            for path in paths:
                print(" -", path)

        save_report(duplicates)
        print("\nReport saved as duplicate_report.csv")

    else:
        print("\nNo duplicate files found.")


if __name__ == "__main__":
    main()
