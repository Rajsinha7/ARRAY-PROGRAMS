#                Find the Maximum and Minimum Element

arr = [1,2,3,4]

maxi = mini = arr[0]

for element in arr:
    if element > maxi:              #  T.C --> o(n)
        maxi = element              #  S.C --> o(1)

    elif element < mini:
        mini = element

print(maxi,mini)