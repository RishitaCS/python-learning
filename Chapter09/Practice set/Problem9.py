'''Write a program to find out whether a file is identical & matches the content of 
another file.'''

with open("this.txt") as firstFile:
    content1 = firstFile.read()
with open("this_copy.txt") as secondFile:
    content2 = secondFile.read()
if(content1 == content2):
    print("Files are identical")
else:
    print("Files are not identical")