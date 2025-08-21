# 📂 File Management Console App  

A beginner-friendly **Command-Line Interface (CLI) File Organizer** that helps you keep your directories neat and accessible. Supports default or custom folder organization, file opening, and safe file deletion using `send2trash` — all from the terminal!  

---

## 🚀 Features  

- 📁 **Default Folder Organizer**  
  - Automatically organizes files into predefined categories (documents, images, videos, etc.)  

- ⚙️ **Custom Folder Organizer**  
  - Create your own custom rules for organizing files  

- 📂 **File Opener**  
  - Quickly open files directly from the console  

- 🗑 **Safe File Remover**  
  - Delete files securely using **`send2trash`** (moves them to Recycle Bin instead of permanent deletion)  

- 🖥 **User-Friendly CLI**  
  - Simple menu-based navigation  
  - Fast and efficient workflow  

---

## 🗂️ Project Structure  
File_Management_Console_App/
│
├── main.py # Main CLI entry point
├── Default_folder_organizer.py # Handles default file organization
├── custom_file_organizer.py # Handles custom rules for file organization
├── file_opener.py # Opens files directly
├── file_remover.py # Safely deletes files using send2trash
└── README.md # Project documentation

---

## 🛠️ Technologies Used  

- **Python 3.13.5**  
- Built-in modules:  
  - `os`, `time`, `shutil`, `pathlib`  
- External modules:  
  - `send2trash` (safe deletion to recycle bin)  

---

## 🧑‍🏫 How It Works  

1. **Run** `main.py`  
2. Choose from the following options in the menu:  
   - `1` → Default File Organizer  
   - `2` → Custom File Organizer  
   - `3` → Open Files  
   - `4` → Delete Files (moves to Recycle Bin with `send2trash`)  
   - `5` → Exit  

---

## 📌 Requirements  

- Python 3.7 or above  
- Install dependencies:  

```bash
pip install send2trash
```

---

## 🧰 Setup Instructions
```bash
git clone https://github.com/yourusername/file-management-console-app.git
cd file-management-console-app
python main.py
```

---

## 📄 License
**This project is licensed under the MIT License. See *LICENSE* for details.**

---

## 🙌 Credits
Developed by Rayyan Aqeel

---

## 🌟 Show Your Support
If you like this project:
- ⭐ Star the repo
- 🐛 Report bugs
- ✅ Suggest features
- 🔗 Share it!
