# 30. Importing Modules (`random` and `math`)
# Demonstrates using Python's built-in libraries.
import random
import math

# Using the math module
radius = 5
area = math.pi * (radius ** 2)
print(f"The area of a circle with radius {radius} is {area:.2f}")

# Using the random module
random_int = random.randint(1, 100)
print(f"A random number between 1 and 100: {random_int}")

choices = ["rock", "paper", "scissors"]
random_choice = random.choice(choices)
print(f"Random choice: {random_choice}")