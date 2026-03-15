'''Write a program to find the maximum of the numbers in a list using the reduce 
function. '''
from functools import reduce
def findmax(a,b):
    if(a>b):
        return a
    return b

l = [1, 2, 3, 4, 5, 10]
max = reduce(findmax, l)
print(max)