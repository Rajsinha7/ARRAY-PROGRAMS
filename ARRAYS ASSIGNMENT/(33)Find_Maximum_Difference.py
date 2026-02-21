# Find Maximum Difference (j > i)


def max_difference(arr):
    if len(arr) < 2:
        return 0
    
    min_val = arr[0]
    max_diff = arr[1] - arr[0]
    
    for i in range(1, len(arr)):
        current_diff = arr[i] - min_val
        max_diff = max(max_diff, current_diff)
        min_val = min(min_val, arr[i])
    
    return max_diff



arr = [7,1,5,3,6,4]
print(max_difference(arr))


# T.C = O(n)
# S.C = O(1)