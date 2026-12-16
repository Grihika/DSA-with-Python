nums = [1, 2, 3, 4]
ans = []
total = 0
for i in range(0, len(nums)):
    total += nums[i]
    ans.append(total)
print(ans)