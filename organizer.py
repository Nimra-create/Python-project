import argparse
import logging
import shutil
from pathlib import Path


FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "PDFs": [".pdf"],
    "Documents": [".doc", ".docx", ".txt", ".rtf", ".odt"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"],
    "Presentations": [".ppt", ".pptx"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".php", ".java", ".cpp"],
}


def setup_logger() -> None:
    logging.basicConfig(
        filename="file_organizer.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def get_category(file_extension: str) -> str:
    for category, extensions in FILE_CATEGORIES.items():
        if file_extension.lower() in extensions:
            return category

    return "Others"


def get_unique_path(destination_path: Path) -> Path:
    """
    If file already exists, create a new name:
    cv.pdf -> cv_1.pdf
    cv_1.pdf -> cv_2.pdf
    """
    if not destination_path.exists():
        return destination_path

    counter = 1
    parent = destination_path.parent
    stem = destination_path.stem
    suffix = destination_path.suffix

    while True:
        new_path = parent / f"{stem}_{counter}{suffix}"
        if not new_path.exists():
            return new_path
        counter += 1


def organize_folder(folder_path: Path, dry_run: bool = False) -> None:
    if not folder_path.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder_path}")

    if not folder_path.is_dir():
        raise NotADirectoryError(f"Path is not a folder: {folder_path}")

    for item in folder_path.iterdir():
        if item.is_dir():
            continue

        category = get_category(item.suffix)
        category_folder = folder_path / category
        destination_path = category_folder / item.name
        destination_path = get_unique_path(destination_path)

        if dry_run:
            print(f"[DRY RUN] Would move: {item.name} -> {category}/")
            continue

        category_folder.mkdir(exist_ok=True)
        shutil.move(str(item), str(destination_path))

        print(f"Moved: {item.name} -> {category}/")
        logging.info("Moved %s to %s", item.name, category)


def main() -> None:
    setup_logger()

    parser = argparse.ArgumentParser(
        description="Organize files in a folder by file type."
    )

    parser.add_argument(
        "--path",
        required=True,
        help="Folder path to organize",
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without moving files",
    )

    args = parser.parse_args()

    folder_path = Path(args.path).expanduser().resolve()

    try:
        organize_folder(folder_path, dry_run=args.dry_run)
    except Exception as error:
        print(f"Error: {error}")
        logging.error("Error occurred: %s", error)


if __name__ == "__main__":
    main()