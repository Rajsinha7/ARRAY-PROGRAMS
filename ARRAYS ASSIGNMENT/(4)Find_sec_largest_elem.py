#              Find the second largest element

arr = [1,2,3,4]

First = None
Second = None                                        #t.c --> o(n)
                                                     #s.c-->o(1)
for element in range(len(arr)):
   if First is None or arr[element] > First:
      Second = First
      First = arr[element]

   elif Second is None or arr[element] > Second:
      Second = arr[element]

print(Second)

      