# 5. Largest of Three Numbers (If-Elif-Else)
# Finds the largest number among three inputs.
a = 15
b = 25
c = 10

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print(f"The largest number is {largest}.")