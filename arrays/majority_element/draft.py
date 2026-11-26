
arr = [5, 3, 3, 5, 3, 5, 5, 5, 2, 2, 5, 4, 5, 5]

#frequency counting
sub =[3,5]

cnt=[0]*len(sub)
for i in range(len(sub)):
    for j in range(len(arr)):
        if arr[j]==sub[i]:
            cnt[i]+=1

print(cnt)

#O(nk) n is len(arr), k is len(sub)

#hash table
freq = {}

for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

print("freq table",freq) 

#O(n) n is len(arr)


#the Hash Map approach is simpler and more efficient than Divide and Conquer.