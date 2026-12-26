# Python File Organizer

## About the Project
A simple Python automation tool developed as part of my CodeAlpha Python Internship.

This project automatically organizes image files by moving them from a selected folder into a separate destination folder.

## Features
- Detects `.jpg`, `.jpeg`, and `.jfif` image files.
- Supports uppercase and lowercase extensions.
- Automatically creates a destination folder.
- Prevents duplicate filenames from being overwritten.
- Handles file movement errors.
- Displays a summary of moved, skipped, and failed files.

## Technologies Used
- Python
- pathlib
- shutil

## Project Structure
```text
CodeAlpha_TaskAutomation/
├── main.py
├── README.md
├── requirements.txt
└── test_files/
```

## How to Run

1. Install Python 3.
2. Clone or download this repository.
3. Open the project directory in your terminal.
4. Run the following command:

```bash
python main.py
```

5. Enter the path of the folder containing your images.

## Example Output

```text
Folder found!

Moved: photo1.jpg
Skipped: photo2.jpg (Already exists)

====== SUMMARY ======
Successfully moved: 1
Skipped: 1
Failed: 0
```

## Internship
Developed for the CodeAlpha Python Internship.

## Author
Abdullah Khalid
