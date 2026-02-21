#  Move Zeroes to End: Move all zeroes in an array to the end while maintaining the order of non-zero elements.

def move_zeroes(arr):
    k = 0
    
    
    for i in range(len(arr)):
        if arr[i] != 0:
            arr[k] = arr[i]
            k += 1
    
    
    for i in range(k, len(arr)):
        arr[i] = 0
    
    return arr



arr = [0,1,0,3,12]
print(move_zeroes(arr))


# T.C = O(n)
# S.C = O(1)
