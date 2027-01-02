arr = [2, 4, 3, 5, 7, 8]
target_sum = 10

found = False
for i in range(len(arr)):
    for j in range(i+1, len(arr)):
        if arr[i] + arr[j] == target_sum:
            print("Pair found:", arr[i], arr[j])
            found = True
            break

    if found:
        break
    
if not found:
    print("No pair found with the given sum.")

"""Time Complexity: O(n^2)
Space Complexity: O(1)"""