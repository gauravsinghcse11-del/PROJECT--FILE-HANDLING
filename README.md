Python File Management System
A command-line file management application built using Python and the built-in pathlib module. It allows users to create, read, update, and delete files through a simple interactive menu.
Features
- Create: Create a new text file and write content into it.
- Read: Display the contents of an existing text file.
- Update: Rename a file, overwrite its contents, or append new content.
- Delete: Remove an existing file.
- File discovery: Recursively list files and folders in the current working directory before creating, reading, or deleting a file.
- Error handling: Handle invalid menu input and report file operation errors.
Technologies Used
- Python 3.6+
- pathlib — object-oriented file and path manipulation
- Python built-in exception handling
No external packages are required.
Getting Started
1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the following command:
   python project1.py
   If your system uses python3, run python3 project1.py instead.
How to Use
After running the program, the following menu appears:
Press 1 for creating a file
Press 2 for reading a file
Press 3 for updating a file
Press 4 for deleting a file
Tell your response:
Option	Operation	Description
1	Create	Enter a file name and the content to save.
2	Read	Enter the path to a file to display its contents.
3	Update	Select an existing file and choose an update operation.
4	Delete	Enter the path to an existing file to remove it.
Update Options
Option	Action
1	Rename the file
2	Overwrite the existing content
3	Append new content
Example
Create a file named notes.txt by selecting option 1 and entering the desired text when prompted. Run the program again and select option 2 to read the saved content.
Project Structure
.
├── project1.py    # Main Python program
└── README.md      # Project documentation
Concepts Practiced
- CRUD operations (Create, Read, Update, Delete)
- File handling using pathlib
- Functions and conditional statements
- Loops and directory traversal
- User input and exception handling
Limitations
- The program performs one selected operation per run.
- It is designed for text files; it does not manage binary contents.
- Paths are interpreted relative to the current working directory unless an absolute path is entered.
- Deleting or overwriting a file is immediate and does not include a confirmation prompt or automatic backup. Use test files when experimenting.
Future Improvements
- Add a continuous menu with an exit option.
- Add a confirmation prompt before deleting or overwriting files.
- Support creating, renaming, and deleting directories.
- Add file search and filtering.
- Develop a graphical user interface (GUI).
