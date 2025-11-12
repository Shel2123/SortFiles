import os
import shutil

def sort_files(folder_path):
    categories = {
        "MUSIC": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
        "VIDEO": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
        "PDF": [".pdf"],
        "IMAGE": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp"],
        "DOCUMENTS": [".doc", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
        "ARCHIVES": [".zip", ".rar", ".7z"],
        "CFGs": [".conf"],
        "TORRENTS": [".torrent"],
        "EXEs": [".exe"]
    }

    for category in categories.keys():
        os.makedirs(os.path.join(folder_path, category), exist_ok=True)
    os.makedirs(os.path.join(folder_path, "OTHER"), exist_ok=True)

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isdir(file_path):
            continue

        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        moved = False
        for category, extensions in categories.items():
            if ext in extensions:
                shutil.move(file_path, os.path.join(folder_path, category, filename))
                moved = True
                break

        if not moved:
            shutil.move(file_path, os.path.join(folder_path, "OTHER", filename))

    print("Sorted!")

if __name__ == "__main__":
    path = input("Enter path to the folder: ").strip()
    if os.path.exists(path):
        sort_files(path)
    else:
        print("Folder not found.")

