nums = [-5, 0, -2]

# Brute Force Approach (T.C. = O(n**2))
max_pro = float("-inf")
for i in range(0, len(nums)):
    pro = 1
    for j in range(i, len(nums)):
        pro *= nums[j]
        max_pro = max(pro, max_pro)
# print(max_pro) 

# Optimal Approach (Prefix Suffix Algoritm)
prefix_pro = 1
suffix_pro = 1
max_pro = float("-inf")
n = len(nums)
for i in range(0, n):
    if prefix_pro == 0:
        prefix_pro = 1
    if suffix_pro == 0:
        suffix_pro = 1

    prefix_pro *= nums[i]
    suffix_pro *= nums[n-i-1]
    max_pro = max(max_pro, max(suffix_pro, prefix_pro))

print(max_pro)
