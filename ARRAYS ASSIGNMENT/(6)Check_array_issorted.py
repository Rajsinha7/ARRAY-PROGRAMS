#                     Check if Array is sorted

arr = [1,2,3,4,5]

A = True

for i in range(len(arr)-1):
    if arr[i] > arr[i + 1]:
        A = False

    break
print(A)