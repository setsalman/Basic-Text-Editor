📝 Simple Text Editor (Python + Tkinter)

A lightweight, beginner-friendly text editor built with Python’s Tkinter library.
It comes with essential file operations like New, Open, Save, and Exit, and provides a clean, minimal UI for writing and editing .txt files.

✨ Features

---New File → Start with a blank editor.
---Open File → Load and edit any .txt file from your system.
---Save File → Save your work with a custom filename.
---Exit → Close the editor safely.
---Simple UI with Tkinter (resizable, scrollable, easy to extend).

🎨 UI Preview

---The app opens in an 800x600 window with:
---A menu bar (File → New, Open, Save, Exit).
---A large text area (supports word wrapping and custom fonts).

🛠️ How It Works

---Tkinter is used to create the GUI.
---File operations are handled with filedialog and messagebox.
---The text editor area is managed using Tkinter’s Text widget.

Functions:

---new_file() → Clears the text box.
---open_file() → Reads a .txt file and loads it into the editor.
---save_file() → Writes current content into a .txt file.

🚀 Getting Started

1. Clone this repo:
                git clone https://github.com/setsalman/Basic-Text-Editor
                cd simple-text-editor

2. Run the script:
                python text_editor.py


No extra dependencies required — only Python’s built-in tkinter library. ✅