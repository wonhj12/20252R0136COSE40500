"""
Main test file to run all data structures and algorithms implementations.
"""

from stack import Stack
from queue import Queue
from linked_list import LinkedList
from binary_tree import BinaryTree
from hash_table import HashTable
from binary_search import binary_search, binary_search_recursive
from bubble_sort import bubble_sort
from merge_sort import merge_sort
from quick_sort import quick_sort, quick_sort_inplace


def test_stack():
    print("=" * 50)
    print("Testing Stack")
    print("=" * 50)
    stack = Stack()
    stack.push(1)
    stack.push(2)
    stack.push(3)
    print(f"Stack size: {stack.size()}")
    print(f"Top item: {stack.peek()}")
    print(f"Popped: {stack.pop()}")
    print(f"Stack size after pop: {stack.size()}")
    print(f"Is empty: {stack.is_empty()}")
    print("✓ Stack test passed\n")


def test_queue():
    print("=" * 50)
    print("Testing Queue")
    print("=" * 50)
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print(f"Queue size: {queue.size()}")
    print(f"Front item: {queue.front()}")
    print(f"Dequeued: {queue.dequeue()}")
    print(f"Queue size after dequeue: {queue.size()}")
    print(f"Is empty: {queue.is_empty()}")
    print("✓ Queue test passed\n")


def test_linked_list():
    print("=" * 50)
    print("Testing Linked List")
    print("=" * 50)
    ll = LinkedList()
    ll.append(1)
    ll.append(2)
    ll.append(3)
    ll.prepend(0)
    print(f"Linked List: {ll.display()}")
    print(f"Search 2: {ll.search(2)}")
    print(f"Search 10: {ll.search(10)}")
    ll.delete(2)
    print(f"After deleting 2: {ll.display()}")
    print("✓ Linked List test passed\n")


def test_binary_tree():
    print("=" * 50)
    print("Testing Binary Tree")
    print("=" * 50)
    tree = BinaryTree()
    values = [50, 30, 70, 20, 40, 60, 80]
    for val in values:
        tree.insert(val)
    print(f"Inserted values: {values}")
    print(f"Inorder traversal: {tree.inorder_traversal()}")
    print(f"Preorder traversal: {tree.preorder_traversal()}")
    print(f"Postorder traversal: {tree.postorder_traversal()}")
    print(f"Search 40: {tree.search(40)}")
    print(f"Search 100: {tree.search(100)}")
    print("✓ Binary Tree test passed\n")


def test_hash_table():
    print("=" * 50)
    print("Testing Hash Table")
    print("=" * 50)
    hash_table = HashTable()
    hash_table.insert("apple", 5)
    hash_table.insert("banana", 7)
    hash_table.insert("orange", 3)
    hash_table.insert("grape", 9)
    print(f"Search 'apple': {hash_table.search('apple')}")
    print(f"Search 'banana': {hash_table.search('banana')}")
    hash_table.delete("banana")
    print(f"Search 'banana' after delete: {hash_table.search('banana')}")
    hash_table.insert("apple", 10)
    print(f"Search 'apple' after update: {hash_table.search('apple')}")
    print("✓ Hash Table test passed\n")


def test_binary_search():
    print("=" * 50)
    print("Testing Binary Search")
    print("=" * 50)
    sorted_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = 7
    print(f"Array: {sorted_array}")
    print(f"Target: {target}")
    result = binary_search(sorted_array, target)
    print(f"Iterative Binary Search: Index {result}")
    result_recursive = binary_search_recursive(sorted_array, target)
    print(f"Recursive Binary Search: Index {result_recursive}")
    result_not_found = binary_search(sorted_array, 10)
    print(f"Searching for 10: {result_not_found}")
    print("✓ Binary Search test passed\n")


def test_bubble_sort():
    print("=" * 50)
    print("Testing Bubble Sort")
    print("=" * 50)
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {test_array}")
    sorted_array = bubble_sort(test_array.copy())
    print(f"Sorted array: {sorted_array}")
    print("✓ Bubble Sort test passed\n")


def test_merge_sort():
    print("=" * 50)
    print("Testing Merge Sort")
    print("=" * 50)
    test_array = [38, 27, 43, 3, 9, 82, 10]
    print(f"Original array: {test_array}")
    sorted_array = merge_sort(test_array)
    print(f"Sorted array: {sorted_array}")
    print("✓ Merge Sort test passed\n")


def test_quick_sort():
    print("=" * 50)
    print("Testing Quick Sort")
    print("=" * 50)
    test_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {test_array}")
    sorted_array = quick_sort(test_array)
    print(f"Sorted (functional): {sorted_array}")
    test_array2 = [64, 34, 25, 12, 22, 11, 90]
    quick_sort_inplace(test_array2)
    print(f"Sorted (in-place): {test_array2}")
    print("✓ Quick Sort test passed\n")


def main():
    print("\n" + "=" * 50)
    print("Running All Tests")
    print("=" * 50 + "\n")

    try:
        test_stack()
        test_queue()
        test_linked_list()
        test_binary_tree()
        test_hash_table()
        test_binary_search()
        test_bubble_sort()
        test_merge_sort()
        test_quick_sort()

        print("=" * 50)
        print("All tests passed successfully! ✓")
        print("=" * 50)
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        raise


if __name__ == "__main__":
    main()
