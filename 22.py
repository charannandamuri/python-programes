# 22. List Comprehension
# A concise way to create lists.
# Get the square of numbers from 0 to 9
squares = [x**2 for x in range(10)]
print(f"Squares: {squares}")

# Get even numbers from the squares list
even_squares = [s for s in squares if s % 2 == 0]
print(f"Even Squares: {even_squares}")