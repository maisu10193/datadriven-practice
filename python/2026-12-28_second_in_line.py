# Second in Line | DataDriven daily | 2026-12-28 | Python
# Asked in: Meta
# Q: Return the items at odd positions (first item is position 0).

# Step 1: Loop through positions 0 to len - 1
# Step 2: Odd position (i % 2 == 1) -> add the item

def odd_positions(items):
    result = []
    for i in range(len(items)):
        if i % 2 == 1:
            result.append(items[i])
    return result

# Learned:
# - range() needs a number: range(len(items)), not range(items).
# - i % 2 == 1 = odd position.
# - Shortcuts: range(1, len(items), 2) or items[1::2] (start:end:step).
