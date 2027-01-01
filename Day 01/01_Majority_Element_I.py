lis = [3, 3, 3, 3, 1, 2, 2]
n = len(lis)

# Majority Element => ( > N/2 times)

# Brute Force Approch (T.C = O(n**2))
def fun(lis, n):
    for i in range(0, len(lis), 1):
        count = 0
        for j in range(0, len(lis), 1):
            if lis[i] == lis[j]:
                count +=1
        if count > int(n/2):
            return lis[i]
    return -1

# print(fun(lis, n))

# Better Approch (Hashmap/Dictionary) (T.C = O(n))
hash_map = {}
def fun2(lis, n):
    for i in lis:
        hash_map[i] = hash_map.get(i, 0) +1
    for j in hash_map:
        if hash_map[j] > int(n/2):
            return j
    return -1

# print(fun2(lis, 0))

# Method 2 (sorting) (T.C = O(nlog(n)))
s_lis = sorted(lis)
# freq = 1
def fun3(lis, n):
    for i in range(0, len(lis)):
        if s_lis[i] == s_lis[i-1]:
            freq +=1
        else:
            freq=1
        if freq > int(n/2):
            return s_lis[i]
    return -1

# print(fun(lis, n))

# Optimal Approch (Moore's Voting Algorithm) (T.C. = O(n))
freq = 0
ans = 0
for i in range(1, len(lis)):
    if freq == 0:
        ans = lis[i]
    if ans == lis[i]:
        freq +=1
    else:
        freq -=1
print(ans)