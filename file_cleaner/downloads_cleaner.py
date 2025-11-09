import os
import time
from pathlib import Path

DRY_RUN = False

home_directory = Path.home()
path = os.path.join(home_directory, 'Downloads')

days_threshold = 14

file_types_to_delete = ['.patch', '.aab', '.apk', '.ipa']

def clean_downloads():
    print("--- Starting File Cleanup ---")

    if DRY_RUN:
        print("Dry mode. No files will be deleted")

    print(f"Target dir: {path}")

    threshold_seconds = days_threshold * 24 * 60 * 60

    current_time = time.time()

    if not os.path.exists(path):
        print(f"Error not found")
        return

    deleted_count = 0

    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)

        name, extension = os.path.splitext(filename)

        if os.path.isfile(file_path) and extension.lower() in file_types_to_delete:
            try:
                file_mod_time = os.path.getmtime(file_path)
                file_age_seconds = current_time - file_mod_time

                if file_age_seconds > threshold_seconds:
                    if DRY_RUN:
                        print(f"[Would delete]: {filename} (Age: {file_age_seconds / (24*60*60):.1f} days)")
                    else:
                        print(f"[Deleting]: {filename} (Age: {file_age_seconds / (24*60*60):.1f} days)")
                        os.remove(file_path)
                        deleted_count +=1
            except Exception as e:
                print(f"Error processing {filename}: {e}")
    if DRY_RUN:
        print ("Dry run complete")
    else:
        print(f"Cleanup complete. Deleted {deleted_count}")

if __name__ == "__main__":
    clean_downloads()
