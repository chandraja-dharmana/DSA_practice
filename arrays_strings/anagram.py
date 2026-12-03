# Given two strings s and t, return true if 
# t is an anagram of s, and false otherwise.

# # True
# s = "anagram"
# t = "nagaram"

# False
s = "rat"
t = "car"

# Assumed length of s should be equal to length of t

# ################################################################################

# # Brute force
# state_val = True

# for i in t:
#     if i not in s:
#         #print("not an anagram")
#         state_val = False
#         break

# if state_val:
#     print("is an anagram")
# else:
#     print("not an anagram")

# ################################################################################

# Single hash table
freq = {}

for ch in s: # then do it for t
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

print("freq table",freq)  #HASH TABLE

for ch in t:
    if ch in freq:
        freq[ch] -= 1

print("freq table",freq)  #HASH TABLE



if all(val == 0 for val in freq.values()):
    print("is an anagram")
else:
    print("not an anagram")

# ################################################################################




