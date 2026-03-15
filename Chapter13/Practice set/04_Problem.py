'''Write a program to filter a list of numbers which are divisible by 5. '''
def divisible5(n):
    if(n%5==0):
        return True
    return False

l = [1, 2, 3, 4, 5, 10]
result = list(filter(divisible5, l))
print(result)