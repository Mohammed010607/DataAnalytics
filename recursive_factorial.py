def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n*factorial(n-1)
    
try:
    num = int(input("Enter +ve: "))
    if num<0:
        print("Only +ve numbers allowed")
    else:
        result = factorial(num)
        print(f"Factorial of {num} is {result}")

except ValueError:
    print("Invalid input. Please enter a positive integer.")