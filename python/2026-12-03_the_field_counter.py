# The Field Counter | DataDriven daily | 2026-12-03 | Python
# Asked in: eHealth
# Q: Count how many records have each value for a key. Skip records without the key.

# Step 1: Create an empty dict = result
# Step 2: Go through each record
# Step 3: Skip records without the key
# Step 4: New value? Start at 0. Then add 1.

def count_key_occurrences(records, key):
    result = {}
    for x in records:
        if key not in x:
            continue
        value = x[key]
        if value not in result:
            result[value] = 0
        result[value] += 1
    return result

# Learned:
# - Like SQL GROUP BY + COUNT, but I count by hand, one record at a time.
# - dict["key"] = x sets, dict["key"] reads, dict["key"] += 1 adds 1.
# - "x" in dict checks keys only, not values.
# - Check before x[key], or it crashes (KeyError).
# - continue = skip this one, go to the next.
# Counting pattern: empty dict -> loop -> skip bad -> new? set 0 -> += 1 -> return
