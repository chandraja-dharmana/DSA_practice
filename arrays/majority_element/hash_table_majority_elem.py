
arr = [2, 2, 1, 1, 1, 2, 2]
#arr = [5, 3, 3, 5, 3, 5, 5, 5, 2, 2, 5, 4, 5, 5]
#arr = [7, 7, 5, 7, 5, 1, 5, 7, 5, 5, 7, 7, 5, 5, 5, 5]


# Method 1
# brute-force-friendly frequency counting approach using a Hash Map.

freq = {}

for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

print("freq table",freq)  #HASH TABLE

# #not needed
# import math
# num_limit = math.floor(len(arr)/2)
# print("num_limit:",num_limit)
num_limit = len(arr)//2

for key,val in freq.items():
    if val>num_limit: # NO EQUAL TO HERE
        print("majority element: ",key)

################################################################################


