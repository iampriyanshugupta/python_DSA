arr = [1, 3, 4, 5, 6]
n = len(arr) + 1 

total_sum = n * (n + 1) // 2
actual_sum = 0

for num in arr:
    actual_sum += num

#actual_sum = sum(arr)

missing_number = total_sum - actual_sum
print("The missing number is:", missing_number)

"""
Time Complexity: O(n)
Space Complexity: O(1)
"""