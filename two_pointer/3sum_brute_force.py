# 3 sum
# Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]]
# such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

#the solution set must not contain duplicate triplets.

nums = [-1, 0, 1, 2, -1, -4]
# Output: [[-1,-1,2],[-1,0,1]]

# nums = [0, 1, 1]
# #Output: []

# nums = [0, 0, 0]
# #Output: [[0,0,0]]

#######################################################################

# BRUTE FORCE WITH SORTING 
# SORTING at the right place - in the beginning
arr_len=len(nums)
nums.sort() 
res_lst=[]

for i in range(0,arr_len-2):
    for j in range(i+1,arr_len):
        for k in range(j+1,arr_len):
            # print(i,j,k)
            # Check whether nums[i] + nums[j] + nums[k] == 0
            if nums[i] + nums[j] + nums[k] == 0:
                tmp = [nums[i],nums[j],nums[k]]
                if tmp not in res_lst:
                    res_lst.append(tmp)

print(res_lst)


#######################################################################

# # BRUTE FORCE WITH SORTING 
# # SORTING at the wrong place 
# arr_len=len(nums)
# res_lst=[]

# for i in range(0,arr_len-2):
#     for j in range(i+1,arr_len):
#         for k in range(j+1,arr_len):
#             print(i,j,k)
#             # Check whether nums[i] + nums[j] + nums[k] == 0
#             if nums[i] + nums[j] + nums[k] == 0:
#                 tmp = sorted([nums[i],nums[j],nums[k]])
#                 if tmp not in res_lst:
#                     res_lst.append(tmp)

# print(res_lst)


#######################################################################

# # ONLY BRUTE FORCE

# arr_len=len(nums)
# ind_lst=[]

# for i in range(0,arr_len-2):
#     for j in range(i+1,arr_len):
#         for k in range(j+1,arr_len):
#             print(i,j,k)
#             # Check whether nums[i] + nums[j] + nums[k] == 0
#             if nums[i] + nums[j] + nums[k] == 0:
#                 ind_lst.append([nums[i],nums[j],nums[k]])

# print(ind_lst)
# # avoids duplicate index combinations, but it 
# # doesn't necessarily avoid duplicate value triplets.

#######################################################################