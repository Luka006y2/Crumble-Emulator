# This file is part of Crumble Emulator.

# Crumble Emulator is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License
# as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.

# Crumble Emulator is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied 
# warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.

# You should have received a copy of the GNU General Public License along with Crumble Emulator. If not, see
# <https://www.gnu.org/licenses/>. 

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