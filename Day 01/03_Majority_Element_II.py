nums = [1, 1, 3, 2, 1, 2, 2, 2]

# Brute Force Approach (T.C. = O(n**2))
n = len(nums)
ans = {}
for i in range(0, n):
    count = 0
    if nums[i] not in ans:
        for j in range(0, n):
            if nums[i] == nums[j]:
                count +=1
        if count > int(n/3):
            ans[nums[i]] = count
# print(ans)


# Optimiza Approach

# Method 1 (hash_map)
n = len(nums)
ans = {}
hash_map = {}
for i in nums:
    hash_map[i] = hash_map.get(i, 0) +1
for i in hash_map:
    if hash_map[i] > int(n/3):
        ans[nums[i]] = count
print(ans)

# Moore's Voting Algorithm
n = len(nums)
ans = []
freq = 0
for i in range(0, n):
    if freq == 0:
        ans = nums[i]
    if ans == nums[i]:
        freq +=1
    else:
        freq -=1
