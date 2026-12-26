from pathlib import Path
import shutil

# Ask User for Folder path
folder_path=input("Enter Folder Path: ")

# Convert it into Path object
folder=Path(folder_path)

if folder.exists() and folder.is_dir():
    moved_count=0
    skipped_count=0
    failed_count=0
    print("\nFolder found!")

#     finding All Image files
    image_files=[]
    for file in folder.iterdir():
        if file.is_file() and file.suffix.lower() in [".jpg", ".jpeg" , ".jfif"]:
            image_files.append(file)
    if not image_files:
        print("No image files found!")
#     Displaying their Names
    else:
        destination = folder.parent / "organized_images"
        destination.mkdir(exist_ok=True)
        for file in image_files:
            target = destination/file.name
            if target.exists():
                print(f'Skipped: {file.name}(Already exists)')
                skipped_count += 1
                continue
            try:
                shutil.move(file,target)
                moved_count+=1
                print(f'Moved: {file.name}')
            except Exception as e:
                print(f'Failed:{file.name} | Error: {e}')
                failed_count+=1
        print("\n======SUMMARY======")
        print(f'Successfully moved: {moved_count}')
        print(f'Skipped: {skipped_count}')
        print(f'Failed:{failed_count}')

else:
    print("Folder Path not Found!")
