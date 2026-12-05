import tkinter as tk
from tkinter import filedialog
import sys

def file_dialogue():
    """Triggers the file dialogue for the selection of a Crumble file"""
    return filedialog.askopenfilename(
        title="Select a file",
        filetypes=[
            ("Crumble file", "*.crm")
        ]
    )

def main() -> str:
    """Makes the user select a Crumble file, whose path is stored as 'file_path'."""
    root = tk.Tk()
    root.withdraw()  # Hide empty Tkinter window
    return file_dialogue()

if __name__ == "__main__":
    main()