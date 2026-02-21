#                   Count Frequency of Element
arr = [1, 2, 2, 3, 1, 2]

freq = {}
                                                    # t.c -->o(n)
for x in arr:                                       # s.c -->o(n)
    
    if x in freq:
        freq[x] = freq[x] + 1
    else:
        freq[x] = 1

print(freq)

