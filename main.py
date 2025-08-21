import time
import Default_folder_organizer
import custom_file_organizer
if __name__ == "__main__":
    while True:
        command = input(
            "1-Default File Organizer\n2-Custom File Organizer\n3-Open files\n4-Delete files\n5-Exit")
        if command == "1":
            Default_folder_organizer.file_organizer()
        elif command == "2":
            custom_file_organizer.file_organizer()
        elif command == "3":
            pass
        elif command == "4":
            pass
        elif command == "5":
            break
    print("Exiting File App...")
    time.sleep(0.5)
