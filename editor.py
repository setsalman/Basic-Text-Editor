import tkinter as tk
from tkinter import filedialog, messagebox

def new_file():
    text.delete(1.0, tk.END)

def open_file():
    file_path = filedialog.askopenfilename(defaultextension = ".txt", filetypes = [("Text Files", "*.txt")])

    if file_path:
        with open(file_path, 'r') as file:
            new_file()
            text.insert(tk.END, file.read())

def save_file():
    file_path = filedialog.asksaveasfile(defaultextension = ".txt", filetypes = [("Text Files", "*.txt")])

    if file_path:
        with open(file_path, 'w') as file:
            file.write(text.get(1,0, tk.END))
            messagebox.showinfo("Info", "File Saved Successfully!!")

# Specifying the main window
root = tk.Tk()
root.title("Davel2")
root.geometry("800x600")

# Specifying the 'File' menu
menu = tk.Menu(root)
root.config(menu = menu)
file_menu = tk.Menu(menu)
menu.add_cascade(label = "File", menu = file_menu)

file_menu.add_command(label = "New", command = new_file)
file_menu.add_command(label = "Open", command = open_file)
file_menu.add_command(label = "Save", command = save_file)

file_menu.add_separator()

file_menu.add_command(label = "Exit", command = root.quit)

# Specifying the text entered by the user
text = tk.Text(root, wrap = tk.WORD, font = ("Helvetica", 12), fg = "black")
text.pack(expand = tk.YES, fill = tk.BOTH)

root.mainloop()






