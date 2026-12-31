arr = [10, 20, 10, 30, 10, 40, 20]

target = 10
frequency = 0

for num in arr:
    if num == target:
        frequency += 1

print("Frequency of", target, "is:", frequency)

"""
Time complexity: O(n)
Space complexity: O(1)
"""