nums = [1, 1, 0, 1, 1, 1]
count = 0
largest = 0

for i in range(0, len(nums)):
    if nums[i] == 1:
        count += 1
    if nums[i] != 1:
        count = 0
    if count > largest:
        largest = count

print(largest)