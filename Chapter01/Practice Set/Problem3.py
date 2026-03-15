# Write a python program to print the contents of a directory using the os module.
# Search online for the function which does that.
import os

# Specify the directory you want to list
directory_path = "/vs coding/.vscode"  # change this to the path you want

try:
    # os.listdir() returns a list of the names in the directory
    contents = os.listdir(directory_path)
    
    print(f"Contents of '{directory_path}':")
    for item in contents:
        print(item)

except FileNotFoundError:
    print("Error: The specified directory does not exist.")
except PermissionError:
    print("Error: You do not have permission to access this directory.")
