'''Write a recursive function to calculate the sum of first n natural numbers.'''

def sum(n):
    if (n == 1): # base condition which doesn’t call the function any further 
        return 1  
    return n+sum(n-1) # function calling itself 

n = int(input("Enter a number: "))
print(f"The sum is: {sum(n)}")