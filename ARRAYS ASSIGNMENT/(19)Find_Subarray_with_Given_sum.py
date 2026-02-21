# Find Subarray with Given Sum.

def find_subarray(arr, target):
    start = 0
    current_sum = 0
    
    for end in range(len(arr)):
        current_sum += arr[end]
        
        while current_sum > target and start <= end:
            current_sum -= arr[start]
            start += 1
        
        if current_sum == target:
            return arr[start:end+1]
    
    return None



arr = [1,2,3,7,5]
target = 12
print(find_subarray(arr, target))



# T.C = O(n)
# S.C = O(1)