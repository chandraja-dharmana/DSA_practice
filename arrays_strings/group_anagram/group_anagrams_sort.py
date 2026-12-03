#Input:
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]

#Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

# all strings might or might not be of the same length

# ################################################################################

# Sorting

sort_strs =[]

for s in strs:
    s1=sorted(s)
    a="".join(s1)
    sort_strs.append(a)

print("original")
print(strs)
print("after sorting")
print(sort_strs)

# Output
# original
# ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
# after sorting
# ['aet', 'aet', 'ant', 'aet', 'ant', 'abt']

lst_match = [sort_strs[0]] #initialize it, actually [[]]
lst_actual= [[strs[0]]]

for i in range(1,len(strs)):
    match_found=False
    str2=sort_strs[i]
    for j in range(len(lst_match)):
        if str2==lst_match[j]:
            match_found = True
            lst_actual[j].append(strs[i])
            break
    if not match_found:
        lst_match.append(str2)
        lst_actual.append([strs[i]])

print(lst_actual) #[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
print(lst_match) #['aet', 'ant', 'abt']


# ################################################################################
