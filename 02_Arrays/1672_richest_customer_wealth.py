accounts = [[1, 5], [7, 3], [3, 5]]
largest = 0

for i in range(len(accounts)):
    total = 0
    for j in range(len(accounts[i])):
        total += accounts[i][j]
    if total > largest:
        largest = total

print(largest)