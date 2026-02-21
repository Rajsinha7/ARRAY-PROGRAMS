# Check If Two Arrays Are Equal:If Two Arrays Contain The Same Elements

def are_equal(arr1, arr2):
    if len(arr1) != len(arr2):
        return False
    
    freq = {}
    
    for num in arr1:
        freq[num] = freq.get(num, 0) + 1
    
    for num in arr2:
        if num not in freq:
            return False
        freq[num] -= 1
        if freq[num] < 0:
            return False
    
    return True



arr1 = [1,2,3]
arr2 = [3,2,1]
print(are_equal(arr1, arr2))



# T.C = O(n)
# S.C = O(n)
