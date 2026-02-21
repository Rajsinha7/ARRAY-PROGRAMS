# Find Equilibrium Index: Find an index such that sum of elements on left = sum on right.

def equilibrium_index(arr):
    total_sum = sum(arr)
    left_sum = 0
    
    for i in range(len(arr)):
        right_sum = total_sum - left_sum - arr[i]
        
        if left_sum == right_sum:
            return i
        
        left_sum += arr[i]
    
    return -1



arr = [-7,1,5,2,-4,3,0]
print(equilibrium_index(arr))


# T.C = O(n)
# S.C = O(1)
