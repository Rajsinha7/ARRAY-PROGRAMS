# Remove Duplicates From Array:Remove duplicates from the array while maintaing order.

def remove_duplicates(arr):
    seen = set()
    result = []
    
    for num in arr:
        if num not in seen:
            result.append(num)
            seen.add(num)
    
    return result



arr = [1,2,2,3,4,3,5]
print(remove_duplicates(arr))


# T.C = O(n)
# S.C = O(n)
