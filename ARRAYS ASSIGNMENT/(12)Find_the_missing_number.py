# Find The Missing Number :Find The Missing Number In AN Array Of Size n Containing Numbers From 1 to n.

def find_missing(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)
    
    return expected_sum - actual_sum



arr = [1,2,4,5]
n = 5
print(find_missing(arr, n))


# T.C = O(n)
# S.C = O(1)

