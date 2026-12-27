# The Long Way Up | DataDriven daily | 2026-12-27 | Python
# Asked in: Amazon
# Q: Sort a list of integers in ascending order without using sort().

# Step 1: Copy the list so the original stays safe
# Step 2: While numbers are left, find the smallest
# Step 3: Add it to result, remove it from the copy
# Step 4: Return result

def sort_ascending(nums):
    left = nums[:]
    result = []
    while left:
        smallest = min(left)
        result.append(smallest)
        left.remove(smallest)
    return result

# Learned:
# - First idea (front or back) fails: some numbers go in the middle.
# - Pick the smallest again and again (like sorting cards in your hand).
# - nums[:] = a copy, so the original list isn't emptied.
# - while left: = repeat until the list is empty.
# - .remove(x) removes the first x (by value). .pop(0) removes by position.
