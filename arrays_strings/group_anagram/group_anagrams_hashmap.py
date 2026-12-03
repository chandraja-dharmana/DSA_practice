
#Input:
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

#Output: [["bat"],["nat","tan"],["ate","eat","tea"]]


hmap = {}

for s in strs:
    key = "".join(sorted(s))

    if key not in hmap:
        hmap[key] = []

    hmap[key].append(s)

print(list(hmap.values()))




# ## Hash Table

# hmaps =[]

# for s in strs:

#     freq = {}
#     for ch in s: # then do it for t
#         if ch in freq:
#             freq[ch] += 1
#         else:
#             freq[ch] = 1

#     hmaps.append(freq)

# print(hmaps)
# # [{'e': 1, 'a': 1, 't': 1}, {'t': 1, 'e': 1, 'a': 1}, {'t': 1, 'a': 1, 'n': 1}, 
# #  {'a': 1, 't': 1, 'e': 1}, {'n': 1, 'a': 1, 't': 1}, {'b': 1, 'a': 1, 't': 1}]





# ################################################################################