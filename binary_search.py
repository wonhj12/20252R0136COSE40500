def binary_search(arr, target):
    """
    Binary Search algorithm for finding a target value in a sorted array.
    Time Complexity: O(log n)
    Space Complexity: O(1)

    Args:
        arr: A sorted list of comparable elements
        target: The element to search for

    Returns:
        The index of the target if found, -1 otherwise
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def binary_search_recursive(arr, target, left=0, right=None):
    """
    Recursive implementation of Binary Search.

    Args:
        arr: A sorted list of comparable elements
        target: The element to search for
        left: Left boundary index
        right: Right boundary index

    Returns:
        The index of the target if found, -1 otherwise
    """
    if right is None:
        right = len(arr) - 1

    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


if __name__ == "__main__":
    # Example usage
    sorted_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = 7

    result = binary_search(sorted_array, target)
    print(f"Iterative Binary Search: Target {target} found at index {result}")

    result_recursive = binary_search_recursive(sorted_array, target)
    print(f"Recursive Binary Search: Target {target} found at index {result_recursive}")

    # Search for non-existent element
    result = binary_search(sorted_array, 10)
    print(f"Searching for 10: {result}")
