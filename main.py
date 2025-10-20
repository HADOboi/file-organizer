import os
import shutil

FILE_TYPES = {
    "Images": [".png", ".jpg", ".jpeg", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", "pptx"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".cpp", ".java"],
    "Others": []
}

#folder-path
folder_path = input("enter path of folder to organize: ")

if not os.path.exists(folder_path):
    print(" ❌ No such folder")
    exit()
    
items = os.listdir(folder_path)

files = [f for f in items if os.path.isfile(os.path.join(folder_path, f))]


#organize-files
for file in files:
    file_path = os.path.join(folder_path, file)
    file_ext = os.path.splitext(file)[1].lower()
    
    moved = False
    for category, extensions in FILE_TYPES.items():
        if file_ext in extensions:
            category_folder = os.path.join(folder_path, category)
            os.makedirs(category_folder, exist_ok = True)
            shutil.move(file_path, os.path.join(category_folder, file))
            print(f"Moved '{file}' to '{category}/'")
            moved = True
            break
            
    if not moved:
        other_folder = os.path.join(folder_path, "Others")
        os.makedirs(other_folder, exist_ok = True)
        shutil.move(file_path, os.path.join(other_folder, file))
        print(f" Moved '{file}' to 'Others/'")