# Problem: Find the largest element in an array
# Approach: Linear traversal
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

def find_largest(arr):
    largest = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > largest:
            largest = arr[i]
    return largest


if __name__ == "__main__":
    print(find_largest([12, 35, 1, 10, 34, 7]))
    print(find_largest([-12, -5, -20, -3]))
    print(find_largest([5]))
    print(find_largest([7, 7, 7]))