# 3 sum
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

#the solution set must not contain duplicate triplets.

# nums = [-1, 0, 1, 2, -1, -4]
# Output: [[-1,-1,2],[-1,0,1]]

# nums = [0, 1, 1]
# #Output: []

# nums = [0, 0, 0]
# #Output: [[0,0,0]]

nums = [-2, 1, 3, -3, 0, 2, -1]
# Output:
# [
#     [-3, 0, 3],
#     [-3, 1, 2],
#     [-2, -1, 3],
#     [-2, 0, 2],
#     [1, 0, -1]
# ]

#######################################################################

# # THIS WORKS, I wrote
# nums.sort() # [-3, -2, -1, 0, 1, 2, 3]
# res_lst=[]

# len_arr=len(nums)

# for i in range(len_arr):
#     j=i+1 # left l
#     k=len_arr-1 # right r
#     while (j<k):
#         sum_trip = nums[i] + nums[j] + nums[k]
#         if sum_trip == 0:
#             tmp = [nums[i],nums[j],nums[k]]
#             if tmp not in res_lst: # skip duplicates
#                 res_lst.append(tmp)
#             j+=1
#             k-=1
#         elif sum_trip > 0:
#             k-=1
#         else: # sum_trip < 0
#             j+=1

# print(res_lst)

#######################################################################

# standard one, with some improvements
# 1. range(len(nums) - 2)
# 2. skip duplicate first elements, left, right values

nums.sort()
res_lst = []

len_arr = len(nums)

for i in range(len_arr - 2): #last possible valid i is len(nums) - 3

    # Skip duplicate first elements
    if i > 0 and nums[i] == nums[i-1]:
        continue

    j = i + 1
    k = len_arr - 1

    while j < k:

        sum_trip = nums[i] + nums[j] + nums[k]

        if sum_trip == 0:

            res_lst.append([nums[i], nums[j], nums[k]])

            j += 1
            k -= 1

            # checking tmp not in res_lst works, but requires searching
            # the result list every time
            
            # Skip duplicate left values
            while j < k and nums[j] == nums[j-1]:
                j += 1

            # Skip duplicate right values
            while j < k and nums[k] == nums[k+1]:
                k -= 1

        elif sum_trip > 0:
            k -= 1

        else:
            j += 1

print(res_lst)


