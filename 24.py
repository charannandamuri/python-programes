# 23. Dictionary Comprehension
# A concise way to create dictionaries.
# Create a dictionary of numbers and their squares
sq_dict = {x: x**2 for x in range(1, 6)}
print(f"Square dict: {sq_dict}")

# Invert a dictionary
names = {"a": "Alice", "b": "Bob"}
inverted_names = {v: k for k, v in names.items()}
print(f"Inverted dict: {inverted_names}")