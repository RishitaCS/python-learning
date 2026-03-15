# Write a program which finds out whether a given name is present in a list or not.

persons = ["Rohan", "Mahir", "Aditya", "Arjun"]

name = input("Enter the name of person: ")

if(name in persons):
    print("Your name is in the list")
else:
    print("Your name is not in the list")