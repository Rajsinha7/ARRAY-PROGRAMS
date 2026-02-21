#                  Find The Sum Of Element

arr = [1,2,3]

sums = sum(arr)                # t.c--> o(n)
print(sums)                    # s.c-->o(1)


arr = [2,2,3]

total = 0                      # t.c--> o(n)
for element in arr: # s.c-->o(1)
    total = total + element

print(total)