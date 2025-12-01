"""
Queue data structure implementation.
"""


class Queue:
    """A simple queue (First In First Out) implementation."""
    
    def __init__(self):
        """Initialize an empty queue."""
        self.items = []
    
    def enqueue(self, item):
        """
        Add an item to the rear of the queue.
        
        Args:
            item: The item to add.
        """
        self.items.append(item)
    
    def dequeue(self):
        """
        Remove and return the front item from the queue.
        
        Returns:
            The front item, or None if queue is empty.
        """
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        """
        Return the front item without removing it.
        
        Returns:
            The front item, or None if queue is empty.
        """
        if not self.is_empty():
            return self.items[0]
        return None
    
    def rear(self):
        """
        Return the rear item without removing it.
        
        Returns:
            The rear item, or None if queue is empty.
        """
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """
        Check if the queue is empty.
        
        Returns:
            bool: True if empty, False otherwise.
        """
        return len(self.items) == 0
    
    def size(self):
        """
        Get the size of the queue.
        
        Returns:
            int: Number of items in the queue.
        """
        return len(self.items)
    
    def __str__(self):
        """String representation of the queue."""
        return str(self.items)


# Example usage and testing
if __name__ == "__main__":
    queue = Queue()
    
    # Enqueue items
    queue.enqueue(1)
    queue.enqueue(2)
    queue.enqueue(3)
    
    print(f"Queue: {queue}")
    print(f"Front item: {queue.front()}")
    print(f"Rear item: {queue.rear()}")
    print(f"Queue size: {queue.size()}")
    
    # Dequeue items
    print(f"Dequeued: {queue.dequeue()}")
    print(f"Queue after dequeue: {queue}")
