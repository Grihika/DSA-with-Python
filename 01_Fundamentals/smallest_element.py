# Problem: Find the smallest element in an array
# Approach: Linear traversal
# Time Complexity: O(n)
# Auxiliary Space Complexity: O(1)

def find_smallest(arr):
    smallest = arr[0]
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
    return smallest


if __name__ == "__main__":
    print(find_smallest([12, 35, 1, 10, 34, 7]))
    print(find_smallest([-5, -10, -2]))
    print(find_smallest([5]))
    print(find_smallest([7, 7, 7]))