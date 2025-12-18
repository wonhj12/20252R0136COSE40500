class HashTable:
    """
    A Hash Table implementation using separate chaining for collision resolution.
    Time Complexity: O(1) average for insert, search, delete
    """

    def __init__(self, size=10):
        """Initialize hash table with given size."""
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        """
        Hash function to compute index from key.

        Args:
            key: The key to hash

        Returns:
            Hash value (index in table)
        """
        return hash(key) % self.size

    def insert(self, key, value):
        """
        Insert a key-value pair into the hash table.

        Args:
            key: The key
            value: The value to store
        """
        hash_index = self._hash(key)
        bucket = self.table[hash_index]

        # Update if key already exists
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        # Add new key-value pair
        bucket.append((key, value))

    def search(self, key):
        """
        Search for a value by key.

        Args:
            key: The key to search for

        Returns:
            The value if found, None otherwise
        """
        hash_index = self._hash(key)
        bucket = self.table[hash_index]

        for k, v in bucket:
            if k == key:
                return v

        return None

    def delete(self, key):
        """
        Delete a key-value pair from the hash table.

        Args:
            key: The key to delete

        Returns:
            True if deleted, False if key not found
        """
        hash_index = self._hash(key)
        bucket = self.table[hash_index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return True

        return False

    def display(self):
        """Display the hash table contents."""
        for i, bucket in enumerate(self.table):
            if bucket:
                print(f"Bucket {i}: {bucket}")


if __name__ == "__main__":
    # Example usage
    hash_table = HashTable()

    # Insert key-value pairs
    hash_table.insert("apple", 5)
    hash_table.insert("banana", 7)
    hash_table.insert("orange", 3)
    hash_table.insert("grape", 9)

    print("Hash Table Contents:")
    hash_table.display()

    # Search
    print(f"\nSearch 'apple': {hash_table.search('apple')}")
    print(f"Search 'banana': {hash_table.search('banana')}")

    # Delete
    hash_table.delete("banana")
    print("\nAfter deleting 'banana':")
    hash_table.display()

    # Update
    hash_table.insert("apple", 10)
    print("\nAfter updating 'apple' to 10:")
    hash_table.display()
