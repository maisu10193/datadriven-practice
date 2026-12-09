# The Yahtzee Engine | DataDriven daily | 2026-12-09 | Python
# Asked in: Optimove
# Q: Given 5 dice, return a dict of scores for all 13 Yahtzee categories.

# Step 1: Count each number (tally dict)
# Step 2: ones-sixes = number x how many
# Step 3: chance = sum, most = biggest count
# Step 4: 3/4 of a kind, yahtzee from most
# Step 5: full house = counts are [2, 3]
# Step 6: straights from the numbers rolled

def yahtzee_scores(dice):
    counts = {}
    for d in dice:
        if d not in counts:
            counts[d] = 0
        counts[d] += 1

    result = {}
    result["ones"] = 1 * counts.get(1, 0)
    result["twos"] = 2 * counts.get(2, 0)
    result["threes"] = 3 * counts.get(3, 0)
    result["fours"] = 4 * counts.get(4, 0)
    result["fives"] = 5 * counts.get(5, 0)
    result["sixes"] = 6 * counts.get(6, 0)
    result["chance"] = sum(dice)

    most = max(counts.values())
    if most >= 3:
        result["three_of_a_kind"] = sum(dice)
    else:
        result["three_of_a_kind"] = 0
    if most >= 4:
        result["four_of_a_kind"] = sum(dice)
    else:
        result["four_of_a_kind"] = 0
    if most == 5:
        result["yahtzee"] = 50
    else:
        result["yahtzee"] = 0

    if sorted(counts.values()) == [2, 3]:
        result["full_house"] = 25
    else:
        result["full_house"] = 0

    if sorted(counts) == [1, 2, 3, 4, 5] or sorted(counts) == [2, 3, 4, 5, 6]:
        result["large_straight"] = 40
    else:
        result["large_straight"] = 0

    run1 = 1 in counts and 2 in counts and 3 in counts and 4 in counts
    run2 = 2 in counts and 3 in counts and 4 in counts and 5 in counts
    run3 = 3 in counts and 4 in counts and 5 in counts and 6 in counts
    if run1 or run2 or run3:
        result["small_straight"] = 30
    else:
        result["small_straight"] = 0

    return result

# Learned:
# - Counting: new key? set 0. Then ALWAYS += 1 (not else).
# - dict.get(key, 0) = value, or 0 if the key is missing (no crash).
# - dict.values() = only the values. max(), sorted() work on them.
# - sorted(dict) = sorted keys.
# - run1 is True/False: just write "if run1 or run2".
# - Dict key order doesn't matter for equality.
# - Hardest part was understanding the task: list each rule with an example first.
