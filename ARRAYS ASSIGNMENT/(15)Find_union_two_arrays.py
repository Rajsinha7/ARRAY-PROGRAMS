#      Find Union Of Two Arrays

def union_arrays(arr1, arr2):
    return list(set(arr1) | set(arr2))



arr1 = [1,2,2,3,4]
arr2 = [2,4,5,6]
print(union_arrays(arr1, arr2))


# T.C = O(n+m)
# S.C = O(n+m)

