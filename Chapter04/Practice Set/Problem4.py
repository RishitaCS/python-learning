# Write a program to sum a list with 4 numbers. 
numbers = []
f1 = int(input("Enter the marks:- "))
numbers.append(f1)
f2 = int(input("Enter the marks:- "))
numbers.append(f2)
f3 = int(input("Enter the marks:- "))
numbers.append(f3)
f4 = int(input("Enter the marks:- "))
numbers.append(f4)

sum_of_numbers = sum(numbers)
print(sum_of_numbers)