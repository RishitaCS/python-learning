# Recursion is a function which calls itself. 

def factorial(n):
    if (n == 0 or n==1): # base condition which doesn’t call the function any further 
        return 1  
    return n*factorial(n-1) # function calling itself 

n = int(input("Enter a number: "))
print(f"The factorial of this number is: {factorial(n)}")