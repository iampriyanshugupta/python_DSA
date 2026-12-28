arr = [12, 45, 7, 89, 23]

largest = arr[0]
for num in arr:
    if num > largest:
        largest = num
print("Largest element in the array:", largest)

"""
Question 2: Largest Element
- Logic: Compare every element with the current largest.
- Time Complexity: O(n)
- Space Complexity: O(1)
"""