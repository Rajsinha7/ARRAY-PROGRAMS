#             Remove Given Element From An Array

def remove_element(arr, val):
    k = 0   
    
    for i in range(len(arr)):
        if arr[i] != val:
            arr[k] = arr[i]
            k += 1
    
    return arr[:k]



arr = [3,2,2,3]
val = 3
print(remove_element(arr, val))


# T.C = o(n)
# S.C = o(1)

