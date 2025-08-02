import os
import shutil
from tkinter import Tk, filedialog, Button, Label, messagebox
from pathlib import Path

# Define file types and their associated folders
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx"],
    "Scripts": [".py", ".js", ".sh", ".bat"],
    "Archives": [".zip", ".tar", ".gz", ".rar"],
    "Audio": [".mp3", ".wav", ".aac", ".ogg"],
}

def organize_folder(folder_path):
    if not folder_path:
        messagebox.showerror("Error", "No folder selected.")
        return

    files_moved = 0

    for file in os.listdir(folder_path):
        full_path = os.path.join(folder_path, file)

        if os.path.isfile(full_path):
            ext = Path(file).suffix.lower()

            # Determine target folder based on extension
            target_folder = None
            for folder, extensions in FILE_TYPES.items():
                if ext in extensions:
                    target_folder = os.path.join(folder_path, folder)
                    break

            if not ext:
                target_folder = os.path.join(folder_path, "No Extension")
            elif not target_folder:
                target_folder = os.path.join(folder_path, "Others")

            # Move the file
            os.makedirs(target_folder, exist_ok=True)
            shutil.move(full_path, os.path.join(target_folder, file))
            files_moved += 1

    messagebox.showinfo("Done", f"Organized {files_moved} files!")

def browse_folder():
    folder_path = filedialog.askdirectory()
    if folder_path:
        organize_folder(folder_path)

# GUI Setup
root = Tk()
root.title("File Organizer")
root.geometry("300x150")
root.resizable(False, False)

Label(root, text="Organize your files by type", font=("Helvetica", 12)).pack(pady=10)
Button(root, text="Choose Folder", command=browse_folder, width=20).pack(pady=20)

root.mainloop()
