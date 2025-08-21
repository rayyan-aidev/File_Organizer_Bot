def file_organizer():
    from pathlib import Path
    import shutil
    import time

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

    def organize_files(folder, new_folder_list, extentions_dict):
        categories = {

        }
        for folder_name in new_folder_list:
            categories.update({folder_name: extentions_dict[folder_name]})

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
                folder_names = input(
                    "Enter folder names to seperate files into(comma-seperated): ").strip().replace(" ", "")
                folder_name_list = folder_names.split(",")
                extentions_dict = {}
                for folder_name in folder_name_list:
                    extentions = input(
                        f"Enter extentions to include in {folder_name}(comma-seperated): ").strip().replace(" ", "")
                    extentions_dict[folder_name] = extentions.split(",")
                organize_files(target_folder, folder_name_list,
                               extentions_dict)
            else:
                print("Folder not found.")
                continue
        elif command == "2":
            break
        else:
            print("Invalid command.")
    print("Exiting custom file organizer..")
    time.sleep(0.5)
