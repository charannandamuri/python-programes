 # 21. Lambda Function (with `filter`)
# Uses a small, anonymous function (lambda) to filter a list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Get all even numbers
evens = list(filter(lambda x: x % 2 == 0, numbers))

print(f"Original: {numbers}")
print(f"Evens: {evens}")