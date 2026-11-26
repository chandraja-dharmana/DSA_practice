#Given an integer array nums, return an array answer such that 
#answer[i] is equal to the product of all the elements of nums except nums[i].

#Input: 
arr = [1,2,3,4]
#Output: [24,12,8,6]

#Input: 
#arr = [-1,1,0,-3,3]
#Output: [0,0,9,0,0]


def productExceptSelf(nums):
    n = len(nums)
    answer = [1] * n

    # Pass 1: Calculate prefix products
    prefix = 1

    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    # Pass 2: Calculate suffix products
    suffix = 1

    for i in range(n - 1, -1, -1):
        answer[i] *= suffix  #carried on from prefix 
        suffix *= nums[i]

    return answer


nums = [1, 2, 3, 4]
print(productExceptSelf(nums))
