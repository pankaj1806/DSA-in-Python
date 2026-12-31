#Recursion in python     => Function calling itself is called recursion

# Factorial of a number
def factorial(n):
    if(n == 1 or n == 0):
        return 1
    return n*factorial(n-1)     #Recursion(function calls itself with a smaller parameter)

# print(factorial(12))
# print(factorial(13))


def fibonacci(n):
    if n == 1 or n == 2:
        return 1
    return (fibonacci(n-1) + fibonacci(n-2))

print(fibonacci(5))
print(fibonacci(12))
print(fibonacci(28))