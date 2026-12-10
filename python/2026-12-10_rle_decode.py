# RLE Decode | DataDriven daily | 2026-12-10 | Python
# Q: Decode a string like "3a2b1c" (count then letter) into "aaabbc".
#    Counts can be more than one digit.

# Step 1: Empty result and empty num
# Step 2: Go through each character
# Step 3: Digit -> add it to num ("1" -> "12")
# Step 4: Letter -> add letter x int(num), then reset num

def rle_decode(encoded):
    result = ""
    num = ""
    for ch in encoded:
        if ch.isdigit():
            num += ch
        else:
            result += ch * int(num)
            num = ""
    return result

# Learned:
# - First try (even positions = counts) broke on "12a": counts can be 2+ digits.
# - Keep state: num remembers digits until a letter arrives.
# - Each loop picks only if OR else, then moves to the next character.
# - "a" * 3 = "aaa", but "a" * "3" errors -> use int().
# - x % 2 == 0 = even. IndexError = position doesn't exist.
# - += adds/joins. =+ is a bug.
