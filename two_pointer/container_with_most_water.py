
#nums = [1,8,6,2,5,4,8,3,7] #49
nums = [3, 10, 2, 8, 4, 7, 1, 9, 5] #54
#nums = [5, 9, 5, 9, 2, 9, 5, 9, 5, 7] #56
#nums = [4, 12, 3, 8, 6, 14, 2, 9, 5, 11, 7, 13, 3, 10] #120
#nums = [2, 4, 6, 8, 10, 7, 5, 3, 9, 1] #40

#sorting won't work
#sliding window not needed

len_arr = len(nums)
max_area = 0 

l = 0
r = len_arr - 1

while l < r:
    
    cont_len=min(nums[l],nums[r])
    cont_wid=r-l
    curr_area=cont_len*cont_wid
    
    if curr_area > max_area:
        max_area = curr_area
    
    # Move the shorter line
    if nums[l] < nums[r]:
        l += 1
    else:
        r -= 1

print(max_area)
