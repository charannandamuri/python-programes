# 15. Set Operations (Union and Intersection)
# Demonstrates how sets automatically handle duplicates and perform operations.
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

union = set_a | set_b
intersection = set_a & set_b
difference = set_a - set_b

print(f"Set A: {set_a}")
print(f"Set B: {set_b}")
print(f"Union: {union}")
print(f"Intersection: {intersection}")
print(f"Difference (A - B): {difference}")