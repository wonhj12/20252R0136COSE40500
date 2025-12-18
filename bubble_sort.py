def bubble_sort(arr):
    """
    Bubble Sort algorithm for sorting an array in ascending order.
    Time Complexity: O(n^2)
    Space Complexity: O(1)

    Args:
        arr: List of comparable elements

    Returns:
        Sorted list
    """
    n = len(arr)

    for i in range(n):
        # Flag to optimize by detecting if array is already sorted
        swapped = False

        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # If no swapping occurred, array is already sorted
        if not swapped:
            break

    return arr


if __name__ == "__main__":
    # Example usage
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {test_array}")

    sorted_array = bubble_sort(test_array.copy())
    print(f"Sorted array: {sorted_array}")

    # Test with already sorted array
    sorted_test = [1, 2, 3, 4, 5]
    print(f"\nAlready sorted: {sorted_test}")
    result = bubble_sort(sorted_test.copy())
    print(f"Result: {result}")
