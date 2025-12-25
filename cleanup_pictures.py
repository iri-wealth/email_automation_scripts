"""This script looks through a given directory and deletes all the files with the format .png"""
import os

def cleanup_pictures(target_directory):
    """
    Traverses the given directory and deletes all .png files.
    """
    # Check if the directory exists to avoid errors
    if not os.path.exists(target_directory):
        print(f"Error: The directory '{target_directory}' does not exist.")
        return

    print(f"Starting cleanup in: {target_directory}")
    print("-" * 30)

    # os.walk generates the file names in a directory tree
    for root, dirs, files in os.walk(target_directory):
        for filename in files:
            # Check for .png extension (case-insensitive)
            if filename.lower().endswith(".png"):
                file_path = os.path.join(root, filename)
                try:
                    os.remove(file_path)
                    print(f"Deleted: {file_path}")
                except Exception as e:
                    print(f"Error deleting {file_path}: {e}")

    print("-" * 30)
    print("Cleanup complete. .webp files were preserved.")

# --- Implementation ---
# Replace 'YourUsername' with your actual PC username.
# Use forward slashes (/) or double backslashes (\\) in Windows paths.
# path_to_search = "C:\\Users\\MyUserName\\Pictures\\investment tips"

# Uncomment the line below to run the script when you are ready
#cleanup_pictures(path_to_search)