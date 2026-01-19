from pathlib import Path
import shutil
import csv
def analyze_text_file(input_file: str, output_file: str):
    path = Path(input_file)

    if not path.exists():
        print(" File not found:", input_file)
        return

    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    words = text.split()

    report = (
        f"File: {input_file}\n"
        f"Total Lines: {len(lines)}\n"
        f"Total Words: {len(words)}\n"
        f"Total Characters: {len(text)}\n"
    )

    Path(output_file).write_text(report, encoding="utf-8")
    print("✅ Report saved to:", output_file)


def copy_file(src: str, dest: str):
    src_path = Path(src)
    dest_path = Path(dest)

    if not src_path.exists():
        print(" Source file not found:", src)
        return

    dest_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(src_path, dest_path)
    print(f" Copied: {src} → {dest}")


def move_file(src: str, dest: str):
    src_path = Path(src)

    if not src_path.exists():
        print(" Source file not found:", src)
        return

    Path(dest).parent.mkdir(parents=True, exist_ok=True)
    shutil.move(src, dest)
    print(f" Moved: {src} → {dest}")



def filter_csv(input_csv: str, output_csv: str, min_age: int = 18):
    input_path = Path(input_csv)
    if not input_path.exists():
        print(" CSV file not found:", input_csv)
        return

    rows = []
    with open(input_csv, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            row["name"] = row["name"].strip().title()

            row["age"] = int(row["age"])

            if row["age"] >= min_age:
                rows.append(row)

    if not rows:
        print("⚠️ No rows matched the filter condition.")
        return

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f" Filtered CSV saved in: {output_csv}")



def bulk_rename(folder_path: str, prefix: str):
    folder = Path(folder_path)

    if not folder.exists():
        print(" Folder not found:", folder_path)
        return

    files = [f for f in folder.glob("*") if f.is_file()]

    if not files:
        print(" No files found in folder:", folder_path)
        return

    for i, file in enumerate(files, start=1):
        new_name = f"{prefix}_{i}{file.suffix}"
        file.rename(folder / new_name)

    print("✅ Bulk Rename completed for folder:", folder_path)



if __name__ == "__main__":
    print("=== Q1 File Operations & Data Processing ===")

    analyze_text_file("input.txt", "report.txt")

    copy_file("input.txt", "backup/input_copy.txt")

    move_file("backup/input_copy.txt", "moved/input_final.txt")


    filter_csv("users.csv", "filtered_users.csv", min_age=21)

    bulk_rename("images", "photo")
