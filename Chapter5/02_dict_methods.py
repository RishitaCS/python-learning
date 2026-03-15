marks = {
    "Rishita":100,
    "Shubham":90,
    "Rohan":78,
    0 : "Harry"
}

# print(marks.items())

# print(marks.keys())
# print(marks.values())

# marks.update({"Rishita":99,"Renuka":56})
# print(marks)

print(marks.get("Rishita")) # Prints None if key not found
print(marks["Rishita"]) # Returns an error if key not found
