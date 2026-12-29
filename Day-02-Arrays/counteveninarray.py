#Count Even Numbers in an Array

arr = [10, 15, 22, 33, 40, 51, 64]

count = 0
for num in arr:
    if num % 2 == 0:
        count = count+1
print("Count of even numbers in the array is:", count)

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""