# Find The Leader Elements: An Elements Is A Leader If Its Greater Than All Elements To Its Right.

def find_leaders(arr):
    n = len(arr)
    leaders = []
    
    max_right = arr[-1]
    leaders.append(max_right)
    
    for i in range(n-2, -1, -1):
        if arr[i] > max_right:
            max_right = arr[i]
            leaders.append(max_right)
    
    return leaders[::-1]   



arr = [16, 17, 4, 3, 5, 2]
print(find_leaders(arr))


# T.C = O(n)
# S.C = O(n)

