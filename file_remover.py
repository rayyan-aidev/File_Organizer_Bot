def file_remover():
    from pathlib import Path
    from send2trash import send2trash

    def trash_files(name, start_dir=Path.home()):
        """Search for files containing 'name' and ask user before moving them to the Recycle Bin."""
        trashed = []
        skip_folders = {"AppData", "node_modules",
                        ".git"}  # skip heavy folders

        for path in Path(start_dir).rglob("*"):
            try:
                if any(part in skip_folders for part in path.parts):
                    continue  # skip these folders

                if name.lower() in path.name.lower() and path.is_file():
                    choice = input(
                        f"\nFound: {path}\nDo you want to move this file to Recycle Bin? (y/n): ").strip().lower()
                    if choice == "y":
                        send2trash(str(path))
                        print(f"✅ Sent to Recycle Bin: {path}")
                        trashed.append(path)
                    else:
                        print(f"❌ Skipped: {path}")

            except PermissionError:
                continue  # skip restricted files
            except Exception as e:
                print(f"Error handling {path}: {e}")

        return trashed

    while True:
        file = input("Enter file to send to recycle bin: ")
        trashed_files = trash_files(file)

        if trashed_files:
            print("\nSummary - Files moved to Recycle Bin:")
            for f in trashed_files:
                print(f)
        else:
            print("No matching files were trashed.")
