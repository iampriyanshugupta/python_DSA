arr = [5, 2, 8, 1, 9, 3]

smallest = arr[0]
second_smallest = None

for num in arr:
    if num < smallest:
        second_smallest = smallest
        smallest = num
    elif num != smallest:
        if second_smallest is None or num < second_smallest:
            second_smallest = num

if second_smallest is None:
    print("There is no second smallest element in the array.")
else:
    print("The second smallest element in the array is:", second_smallest)

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""