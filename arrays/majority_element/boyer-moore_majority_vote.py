arr = [7, 7, 5, 7, 5, 1, 5, 7, 5, 5, 7, 7, 5, 5, 5, 5]

cnt=0

for i in range(len(arr)):
    if not cnt:
        maj_elem=arr[i]

    if arr[i]==maj_elem:
        cnt+=1
    else:
        cnt-=1

    print("array element",arr[i])
    print("count",cnt)

print("majority element", maj_elem)


#####################################################################

# my implementation - works
# cnt=1 instead of 0

# cnt=1

# maj_elem=arr[0]
# for i in range(len(arr)-1):
#     if arr[i+1]==maj_elem:
#         cnt+=1
#     else:
#         cnt-=1

#     if not cnt:
#         maj_elem=arr[i+1]
#         cnt=1

#     print("array element",arr[i+1])
#     print("count",cnt)

# print("majority element", maj_elem)




