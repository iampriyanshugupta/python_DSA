arr = [10, 25, 8, 45, 32, 45]

second_largest = None
largest = arr[0]    

for num in arr:
    if num > largest:
        second_largest = largest
        largest = num
    elif num != largest:
        if second_largest is None or num > second_largest:
            second_largest = num

print("Second largest element:", second_largest)

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""