def factorial(n):
    if n == 1:
        return
    
    temp = n * factorial(n-1)