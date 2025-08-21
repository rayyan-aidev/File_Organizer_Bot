from pathlib import Path
import shutil
import time


def file_organizer():

    def find_folder(folder_name, start_path=None):
        if start_path is None:
            start_path = Path.home()

        folder_name = folder_name.lower()  # case-insensitive match

        for path in start_path.rglob("*"):
            try:
                if path.is_dir():
                    if path.name.lower() == folder_name:
                        return path
            except PermissionError:
                # Skip system folders we can't access
                continue

        return None

    def organize_files(folder):
        # Define categories
        categories = {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
                       ".webp", ".svg", ".heic", ".heif", ".ico",
                       ".raw", ".cr2", ".nef", ".arw"
                       ],

            "Documents": [".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
                          ".pdf", ".txt", ".rtf", ".odt", ".ods", ".odp",
                          ".csv", ".md", ".tex"
                          ],

            "Videos": [".mp4", ".mkv", ".mov", ".avi", ".wmv", ".flv",
                       ".webm", ".mpeg", ".mpg", ".3gp", ".m4v"
                       ],

            "Music": [".mp3", ".wav", ".aac", ".ogg", ".flac",
                      ".m4a", ".wma", ".alac", ".aiff", ".opus"
                      ],

            "Code":  [".py", ".js", ".html", ".htm", ".css", ".cpp", ".c",
                      ".cs", ".java", ".rb", ".php", ".ts", ".sql", ".sh",
                      ".bat", ".xml", ".json", ".yml", ".yaml"
                      ],

            "Game": [".exe", ".apk", ".xapk", ".obb", ".iso", ".rom",
                     ".sav", ".pak", ".wad", ".unity", ".unity3d", ".rpf"
                     ],

            "Archives": [".zip", ".rar", ".tar", ".gz"],

            "Executable": [".exe", ".msi", ".app", ".run"],

            "Shortcut": [".lnk", ".url", ".desktop"],

            "System": [".log", ".ini", ".cfg", ".sys", ".dll", ".drv"]
        }

        for file in folder.iterdir():
            if file.is_file():
                moved = False
                for category, extensions in categories.items():
                    if file.suffix.lower() in extensions:
                        # Create category folder if not exists
                        category_folder = folder / category
                        category_folder.mkdir(exist_ok=True)

                        # Move the file
                        shutil.move(str(file), str(
                            category_folder / file.name))
                        print(f"Moved {file.name} → {category}/")
                        moved = True
                        break

                # If no category matched
                if not moved:
                    other_folder = folder / "Others"
                    other_folder.mkdir(exist_ok=True)
                    shutil.move(str(file), str(other_folder / file.name))
                    print(f"Moved {file.name} → Others/")

    print("-----------------Folder Organizer -----------------")
    while True:
        command = input("1-Run organizer\n2-Exit\n").strip()
        if command == "1":
            folder = input(
                "Enter folder name to organize(It should be exact same as written in memory): ").strip()
            target_folder = find_folder(folder)

            if target_folder:
                print("✅ Found folder:", target_folder)
                organize_files(target_folder)
            else:
                print("❌ Folder not found.")
                continue
        elif command == "2":
            break
        else:
            print("Invalid command.")
            continue
    print("Exiting file-organizer...")
    time.sleep(0.5)
