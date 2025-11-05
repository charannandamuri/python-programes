# 7. Factorial (While Loop)
# Calculates the factorial of a number using a while loop.
num = 5
factorial = 1
i = 1

while i <= num:
    factorial = factorial * i
    i = i + 1

print(f"The factorial of {num} is {factorial}.")