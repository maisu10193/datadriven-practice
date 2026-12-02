# The Disputed Fare | DataDriven daily | 2026-12-02 | Python
# Asked in: Lyft
# Q: Find 2 fares that add up to target. If several pairs, pick the one
#    whose second leg is earliest. Return positions, or None.

# Step 1: Go through each fare in order (second leg)
# Step 2: Work out the partner needed: target - this fare
# Step 3: Look back at earlier fares for that partner
# Step 4: First match -> return it. None found -> return None

def find_fare_pair(fares, target):
    for j in range(0, len(fares)):
        x = target - fares[j]
        for i in range(0, j):
            if fares[i] == x:
                return [i, j]
    return None

# Learned:
# - Need ONE answer -> return as soon as found. Need MANY -> result list.
# - The rule word ("second leg earliest") decides which loop goes outside.
# - range(0, j) = only positions before j.
# - Solve by hand in a table first, then code.
