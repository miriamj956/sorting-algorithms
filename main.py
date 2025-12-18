L = [9, 3, 1, 5, 29, 2, 30, 6]

# swaps = 0
# swapped = True

# while swapped == True:
#     for i in range(7):
#         if L[i] > L[i+1]:
#             temp = L[i]
#             L[i] = L[i+1]
#             L[i+1] = temp
#             swaps += 1 
#     if swaps == 0:
#         swapped = False       
#     else:
#         swaps = 0
# print(L)

#insertion sort :

for i in range(1, 8):
    key = L[i]
    j = i-1
    while j >= 0 and L[j] > key:
        L[j+1] = L[j]
        j -= 1
    L[j+1] = key
print(L)