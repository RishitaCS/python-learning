# The best way to open and close the file automatically is the with statement.
with open("file.txt") as f:
    print(f.read())

# You dont have to explicitly close the file