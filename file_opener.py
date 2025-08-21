def file_opener():
    from pathlib import Path
    import os

    def find_file(basename, start_dir=Path.home()):
        """Searches for a file anywhere on the C: drive."""
        basename = basename.lower()  # normalize
        matches = []
        print("Searching...")
        for path in Path(start_dir).rglob("*"):  # search all files
            if path.is_file() and path.stem.lower() == basename:
                matches.append(path)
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
