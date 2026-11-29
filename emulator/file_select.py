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

def main():
    """Makes the user select a Crumble file, whose path is stored as 'file_path'."""
    root = tk.Tk()
    root.withdraw()  # Hide empty Tkinter window
    while True:
        file_path = file_dialogue()
        if file_path:
            #print("Crumble Emulator now loading...")
            return file_path
        else:
            file_dialogue_continuance = input(
                "It looks like you haven't selected a file! Would you like to try again? (YES/NO)"
                ).lower()
            #BREAKPOINT: Work out something for GUI version
            if file_dialogue_continuance == "yes":
                pass
            else:
                #CLI VERSION ONLY:
                # input("""Thanks for using Crumble Emulator!
                #      Press ENTER key to exit...""")
                sys.exit()

if __name__ == "__main__":
    main()