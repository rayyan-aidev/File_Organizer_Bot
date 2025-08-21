def file_opener():
    from pathlib import Path
    import os

    def find_file(basename, start_dir=Path.home()):
        """Searches for a file anywhere on the C: drive."""
        matches = []
        skip_folders = {"AppData", "node_modules",
                        ".git"}  # skip heavy folders
        print("Searching...")
        for path in Path(start_dir).rglob("*"):
            try:
                if any(part in skip_folders for part in path.parts):
                    continue  # skip these folders

                if basename.lower() == path.stem.lower() and path.is_file():  # search all files
                    matches.append(path)
            except PermissionError:
                continue  # skip restricted files
            except Exception as e:
                print(f"Error handling {path}: {e}")
        return matches

    while True:
        file_name = input(
            "Enter the file name(Exactly as written in computer memory): ")
        matches = find_file(file_name)

        if matches:
            print(f"Found {len(matches)} file(s):")
            for i, path in enumerate(matches, start=1):
                print(f"{i}. {path}")

            # --- If multiple files found ---
            if len(matches) > 1:
                choice = int(
                    input("Which one do you want to open? Enter number: ")) - 1
                file_path = matches[choice]
            else:
                file_path = matches[0]

            # open file in default application
            os.startfile(file_path)
        else:
            print("File not found.")
