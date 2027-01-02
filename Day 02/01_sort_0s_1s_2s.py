nums = [0, 0, 1, 1, 1, 0, 2, 1]

# Brute Force Approach (T.C. = nlog(n))
# nums.sort()
# print(nums)

# Better Approach (2 Passes) (T.C. = O(n)) 
count_0s = 0
count_1s = 0
count_2s = 0
for i in range(0, len(nums)):
    if nums[i] == 0:
        count_0s += 1
    elif nums[i] == 1:
            count_1s += 1
    elif nums[i] == 2:
            count_2s += 1

idx = 0
for i in range(0, count_0s):
      nums[idx] = 0
      idx +=1    
for i in range(0, count_1s):
      nums[idx] = 1
      idx +=1
for i in range(0, count_2s):
      nums[idx] = 2
      idx +=1

# print(nums)
      
# optimal Approach (DNF(Dutch National Flag/ 3 pointer approach) Algorithm) (1 Pass) (T.C. = O(n))
n = len(nums)
high = n-1
low = 0
mid = 0
while(mid <= high):
    if nums[mid] == 0:
        nums[mid], nums[low] = nums[low], nums[mid] # swap(nums[mid], nums[low])
        mid +=1
        low +=1

    elif nums[mid] == 1:
        mid +=1

    else:
        nums[mid], nums[high] = nums[high], nums[mid] # swap(nums[mid], nums[high])
        high -=1
print(nums)