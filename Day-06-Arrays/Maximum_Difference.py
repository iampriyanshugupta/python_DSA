arr = [7, 1, 5, 3, 6, 4]

minimum = arr[0]
maximum_difference = 0

for i in range(1, len(arr)):
    if arr[i] < minimum:
        minimum = arr[i]
    else:
        difference = arr[i] - minimum
        if difference > maximum_difference:
            maximum_difference = difference

print("Maximum difference:", maximum_difference)

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""