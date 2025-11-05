# 16. Find Duplicates in a List (using a Set)
# A common and efficient way to find unique duplicates.
numbers = [1, 2, 3, 2, 4, 5, 5, 6, 1]
duplicates = set()
seen = set()

for num in numbers:
    if num in seen:
        duplicates.add(num)
    seen.add(num)

print(f"List: {numbers}")
print(f"Duplicates: {list(duplicates)}")