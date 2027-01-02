nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

# Brute Force Approach (T.C. = O(n**2))
maxi = float('-inf') 
for i in range(0, len(nums)):
    sum = 0
    for j in range(i, len(nums)):
        sum += nums[j]
        maxi = max(maxi, sum)
# print(maxi)

# Optimal Approach (Kadane's Algorithm) (T.C. = O(n))
n = len(nums)
total = 0
maxi = float("-inf")
for i in range(0, n):
    total += nums[i]
    maxi = max(maxi, total)
    if total < 0:
        total = 0
print(maxi)