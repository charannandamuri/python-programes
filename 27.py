# 27. Error Handling (try...except...finally)
# Demonstrates how to catch specific errors.
# The `finally` block always executes, e.g., for cleanup.
try:
    numerator = 10
    denominator = int(input("Enter a number to divide 10 by: "))
    result = numerator / denominator

except ZeroDivisionError:
    print("Error: You cannot divide by zero.")
except ValueError:
    print("Error: You must enter a valid number.")
else:
    # `else` runs only if no exceptions were raised
    print(f"Result is {result}")
finally:
    # `finally` runs no matter what
    print("Division attempt finished.")