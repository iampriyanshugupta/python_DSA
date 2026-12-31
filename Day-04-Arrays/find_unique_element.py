arr = [10, 20, 25, 30, 10, 40, 20]

unique = []
for num in arr:
    if num not in unique:
        unique.append(num)

print("Unique elements in the array are:", unique)

"""
Time complexity: O(n^2)
Space complexity: O(n)
"""