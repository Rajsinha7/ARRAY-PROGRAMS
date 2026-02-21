# Find Intersection Of Two Array:Find The Common Elements Between Two Arrays.

def intersection(arr1, arr2):
    freq = {}
    result = []
    
   
    for num in arr1:
        freq[num] = freq.get(num, 0) + 1
  
    for num in arr2:
        if num in freq and freq[num] > 0:
            result.append(num)
            freq[num] -= 1
    
    return result



arr1 = [1,2,2,3,4]
arr2 = [2,2,4,6]
print(intersection(arr1, arr2))

# T.C = O(n+m)
# S.C = O(n)

