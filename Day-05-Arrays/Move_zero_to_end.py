arr = [0, 1, 2, 0, 3, 4, 0]
index = 0

for num in arr:
    if num != 0:
        arr[index] = num
        index += 1   

while index < len(arr):
    arr[index] = 0
    index += 1

print("after updating ", arr)

"""
Time Complexity: O(n)
Space Complexity: O(1)"""