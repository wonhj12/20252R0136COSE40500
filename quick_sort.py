def quick_sort(arr):
    """
    Quick Sort algorithm using divide-and-conquer approach.
    Time Complexity: O(n log n) average, O(n^2) worst case
    Space Complexity: O(log n)

    Args:
        arr: List of comparable elements

    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr

    # Choose pivot (using middle element)
    pivot = arr[len(arr) // 2]

    # Partition into three parts
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sort left and right partitions
    return quick_sort(left) + middle + quick_sort(right)


def quick_sort_inplace(arr, low=0, high=None):
    """
    In-place Quick Sort implementation.

    Args:
        arr: List of comparable elements
        low: Starting index
        high: Ending index
    """
    if high is None:
        high = len(arr) - 1

    if low < high:
        # Partition the array and get pivot index
        pivot_index = partition(arr, low, high)

        # Recursively sort elements before and after partition
        quick_sort_inplace(arr, low, pivot_index - 1)
        quick_sort_inplace(arr, pivot_index + 1, high)

    return arr


def partition(arr, low, high):
    """
    Partition helper function using Lomuto partition scheme.

    Args:
        arr: List to partition
        low: Starting index
        high: Ending index

    Returns:
        Pivot index
    """
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    # Example usage
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {test_array}")

    sorted_array = quick_sort(test_array)
    print(f"Sorted (functional): {sorted_array}")

    # In-place sorting
    test_array2 = [64, 34, 25, 12, 22, 11, 90]
    quick_sort_inplace(test_array2)
    print(f"Sorted (in-place): {test_array2}")
