def merge_sort(arr):
    """
    Merge Sort algorithm using divide-and-conquer approach.
    Time Complexity: O(n log n)
    Space Complexity: O(n)

    Args:
        arr: List of comparable elements

    Returns:
        Sorted list
    """
    if len(arr) <= 1:
        return arr

    # Divide the array into two halves
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    # Recursively sort both halves
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # Merge the sorted halves
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    Merge two sorted arrays into one sorted array.

    Args:
        left: Sorted left array
        right: Sorted right array

    Returns:
        Merged sorted array
    """
    result = []
    i = j = 0

    # Compare elements from left and right arrays
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


if __name__ == "__main__":
    # Example usage
    test_array = [38, 27, 43, 3, 9, 82, 10]
    print(f"Original array: {test_array}")

    sorted_array = merge_sort(test_array)
    print(f"Sorted array: {sorted_array}")

    # Test with larger array
    large_array = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 33, 17]
    print(f"\nOriginal array: {large_array}")
    sorted_large = merge_sort(large_array)
    print(f"Sorted array: {sorted_large}")
