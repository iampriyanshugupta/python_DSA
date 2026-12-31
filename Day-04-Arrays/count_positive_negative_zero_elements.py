arr = [1, -2, 3, 0, -5, 6]

positive = 0
negative = 0
zero = 0

for num in arr:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1

print("Positive elements:", positive)
print("Negative elements:", negative)
print("Zero elements:", zero)

"""
Time complexity: O(n)
Space complexity: O(1)
"""