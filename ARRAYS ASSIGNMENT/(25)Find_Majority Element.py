# Find Majority Element: Find the element that appears more than n/2 times.


def majority_element(arr):
    freq = {}
    n = len(arr)
    
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
        
        if freq[num] > n // 2:
            return num
    
    return None


arr = [2,2,1,1,2,2,2]
print(majority_element(arr))



# T.C = O(n)
# S.C = O(n)
