# 11. Find Max/Min in a List (Iteration)
# Finds the largest and smallest numbers in a list without using built-in functions.
nums = [4, 1, 9, -3, 15, 2]
max_val = nums[0]
min_val = nums[0]

for num in nums:
    if num > max_val:
        max_val = num
    if num < min_val:
        min_val = num

print(f"List: {nums}")
print(f"Max (manual): {max_val}, Min (manual): {min_val}")
# You can also use: print(f"Max (built-in): {max(nums)}")