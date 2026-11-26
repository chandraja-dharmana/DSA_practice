#PARTIALLY DONE, REVISIT LATER

arr = [5, 3, 3, 5, 3, 5, 5, 5, 2, 2, 5, 4, 5, 5]
#print(len(arr)) #14
#maj=len(arr)//2 # 7
#print("greater than:", maj) 8 or more

#similar to merge sort

#hash table if there in no majority element in subarray
freq = {}

for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

print("freq table",freq)  #HASH TABLE

def hash_table(arr):
    num_limit = len(arr)//2

    freq = {}

    for num in arr:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

    for key,val in freq.items():
        if val>num_limit: # NO EQUAL TO HERE
            print("majority element: ",key)

    return key


def split_arr(arr):

    if len(arr) <= 2:
        return arr

    mid = len(arr) // 2

    me_left = split_arr(arr[:mid])
    print("left: ",me_left)

    me_right = split_arr(arr[mid:])
    print("right: ",me_right)

    return maj_elem(me_left, me_right)


def maj_elem(left, right):

    maj_ele_left=hash_table(left)
    maj_ele_right=hash_table(right)
    result=[maj_ele_left,maj_ele_right]


    return result


arr = split_arr(arr)
print(arr)


################################################################################
