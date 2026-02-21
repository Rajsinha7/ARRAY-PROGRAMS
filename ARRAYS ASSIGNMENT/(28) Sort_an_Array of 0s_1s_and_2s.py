#   Sort an Array of 0s, 1s, and 2s: Sort an array consisting of only 0s, 1s, and 2s.

def sort_012(arr):
    count0 = arr.count(0)
    count1 = arr.count(1)
    count2 = arr.count(2)
    
    i = 0
    while count0 > 0:
        arr[i] = 0
        i += 1
        count0 -= 1
    
    while count1 > 0:
        arr[i] = 1
        i += 1
        count1 -= 1
    
    while count2 > 0:
        arr[i] = 2
        i += 1
        count2 -= 1
    
    return arr


arr = [2,0,2,1,1,0]
print(sort_012(arr))


# T.C = O(n)
# S.C = O(1)
