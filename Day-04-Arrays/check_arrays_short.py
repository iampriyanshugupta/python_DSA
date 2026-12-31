arr = [12, 7, 5, 64, 14]

sort = True
for i in range(len(arr)-1):
    if arr[i] > arr[i+1]:
        sort = False
        break

if sort:
    print("Array is sorted")
else:
    print("Array is not sorted")

"""
Time complexity: O(n)
Space complexity: O(1)
"""