class Queue:
    """
    A simple Queue implementation using a list.
    FIFO (First In First Out) data structure.
    """

    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Add an item to the rear of the queue."""
        self.items.append(item)

    def dequeue(self):
        """Remove and return the front item from the queue."""
        if not self.is_empty():
            return self.items.pop(0)
        raise IndexError("Dequeue from empty queue")

    def front(self):
        """Return the front item without removing it."""
        if not self.is_empty():
            return self.items[0]
        raise IndexError("Front from empty queue")

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self.items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self.items)


if __name__ == "__main__":
    # Example usage
    queue = Queue()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    print(f"Queue size: {queue.size()}")
    print(f"Front item: {queue.front()}")
    print(f"Dequeued: {queue.dequeue()}")
    print(f"Queue size after dequeue: {queue.size()}")
