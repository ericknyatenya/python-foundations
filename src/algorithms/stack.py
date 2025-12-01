"""
Stack data structure implementation.
"""


class Stack:
    """A simple stack (Last In First Out) implementation."""
    
    def __init__(self):
        """Initialize an empty stack."""
        self.items = []
    
    def push(self, item):
        """
        Add an item to the top of the stack.
        
        Args:
            item: The item to add.
        """
        self.items.append(item)
    
    def pop(self):
        """
        Remove and return the top item from the stack.
        
        Returns:
            The top item, or None if stack is empty.
        """
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """
        Return the top item without removing it.
        
        Returns:
            The top item, or None if stack is empty.
        """
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """
        Check if the stack is empty.
        
        Returns:
            bool: True if empty, False otherwise.
        """
        return len(self.items) == 0
    
    def size(self):
        """
        Get the size of the stack.
        
        Returns:
            int: Number of items in the stack.
        """
        return len(self.items)
    
    def __str__(self):
        """String representation of the stack."""
        return str(self.items)


# Example usage and testing
if __name__ == "__main__":
    stack = Stack()
    
    # Push items
    stack.push(10)
    stack.push(20)
    stack.push(30)
    
    print(f"Stack: {stack}")
    print(f"Top item: {stack.peek()}")
    print(f"Stack size: {stack.size()}")
    
    # Pop items
    print(f"Popped: {stack.pop()}")
    print(f"Stack after pop: {stack}")
