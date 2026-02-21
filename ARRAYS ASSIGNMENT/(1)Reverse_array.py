#           Reverse an array

arr = [1,2,3,4,5]
print(arr[::-1])


arr = [4,5,6,7]     # 0(n)---> t.c
arr.reverse()       # 0(1)---> s.c
print(arr)


arr = [13,14,15,16]
                                              
n = len(arr)                                 # 0(n)---> t.c

for i in range(n//2):                        # 0(1)---> s.c
   arr[i],arr[n-i-1]= arr[n-i-1],arr[i]

print(arr)