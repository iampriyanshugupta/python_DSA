#Finding the Smallest Number in an Array

arr = [23, 45, 12, 67, 34]

smallest = arr[0]
for num in arr:
    if num < smallest:
        smallest = num
print("Smallest number in the array is:", smallest)

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""