import os
import shutil
from tkinter import Tk, Button, filedialog, messagebox

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov", ".flv"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
}

def organize_folder():
    folder_path = filedialog.askdirectory(title="Select Folder to Organize")
    if not folder_path:
        return

    others_folder = os.path.join(folder_path, "Others")
    os.makedirs(others_folder, exist_ok=True)
    for folder in file_types.keys():
        os.makedirs(os.path.join(folder_path, folder), exist_ok=True)

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isdir(file_path):
            continue

        moved = False
        for folder, extensions in file_types.items():
            if any(filename.lower().endswith(ext) for ext in extensions):
                shutil.move(file_path, os.path.join(folder_path, folder, filename))
                moved = True
                break

        if not moved:
            shutil.move(file_path, os.path.join(others_folder, filename))

    messagebox.showinfo("Success", "Folder successfully organized!")

root = Tk()
root.title("One-Click File Organizer")
root.geometry("300x100")

btn = Button(root, text="Organize Folder", command=organize_folder)
btn.pack(expand=True)

root.mainloop()
 