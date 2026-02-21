#    Find Peak Element: A peak element is greater than its neighbors. Find one such element.

def find_peak(arr):
    left = 0
    right = len(arr) - 1
    
    while left < right:
        mid = (left + right) // 2
        
        if arr[mid] < arr[mid + 1]:
            left = mid + 1
        else:
            right = mid
    
    return arr[left]



arr = [1,2,1,3,5,6,4]
print(find_peak(arr))


# T.C = O(log n)
# S.C = O(1)