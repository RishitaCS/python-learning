# Check that a tuple type cannot be changed in python.
numbers = (1,2,3,4,5,45,876)
numbers[0] = 100
print(numbers) # type error 