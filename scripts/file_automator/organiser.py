import os
import shutil

//this creates directories based on the extension

//point to whatever folder needed
path = "test_downloads"
files = os.listdir(path)

for file in files:
    filename, extension = os.path.splitext(file)
    extension = extension[1:]
    print(extension)

    source_path = os.path.join(path, file)

    if os.path.isfile(source_path):
        destination_dir = os.path.join(path, extension)

        if not os.path.exists(destination_dir):
            os.makedirs(destination_dir)

        shutil.move(source_path, os.path.join(destination_dir, file))
        print(f"Moved {file} to {destination_dir}")

        
