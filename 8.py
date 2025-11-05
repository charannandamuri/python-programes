# 8. Prime Number Check (Loop with `break` and `else`)
# Checks if a number is prime. The `else` block runs only if the loop
# completes without hitting `break`.
num = 13
is_prime = True

if num <= 1:
    is_prime = False
else:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")