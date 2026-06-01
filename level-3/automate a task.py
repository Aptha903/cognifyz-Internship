import os
import shutil

def organize_files(folder_path):
    
    file_types = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
        "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xls", ".xlsx"],
        "Videos": [".mp4", ".mov", ".avi", ".mkv"],
        "Music": [".mp3", ".wav", ".aac"],
        "Archives": [".zip", ".rar", ".tar", ".gz"],
        "Scripts": [".py", ".js", ".java", ".c", ".cpp", ".html", ".css"]
    }

    print(f"\nOrganizing files in: {folder_path}\n{'-'*50}\n")

    
    for file in os.listdir(folder_path):
        file_path = os.path.join(folder_path, file)

        
        if os.path.isdir(file_path):
            continue

    
        _, ext = os.path.splitext(file)
        ext = ext.lower()

        moved = False
        for category, extensions in file_types.items():
            if ext in extensions:
                target_folder = os.path.join(folder_path, category)
                os.makedirs(target_folder, exist_ok=True)
                try:
                    shutil.move(file_path, os.path.join(target_folder, file))
                    print(f" Moved: {file} → {category}/")
                    moved = True
                except PermissionError:
                    print(f"  Skipped (in use): {file}")
                    moved = True
                except Exception as e:
                    print(f" Error moving {file}: {e}")
                    moved = True
                break

        # For unknown file types
        if not moved:
            other_folder = os.path.join(folder_path, "Others")
            os.makedirs(other_folder, exist_ok=True)
            try:
                shutil.move(file_path, os.path.join(other_folder, file))
                print(f"Moved: {file} → Others/")
            except PermissionError:
                print(f"Skipped (in use): {file}")
            except Exception as e:
                print(f" Error moving {file}: {e}")

    print(f"\n✅ File organization complete!\n{'-'*50}\n")

folder_to_organize = r"C:\Users\HP\Downloads"  
organize_files(folder_to_organize)