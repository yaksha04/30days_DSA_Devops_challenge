class ArrayStack:
    def __init__(self, capacity=100):
        self.stack = [None] * capacity
        self.top_index = -1
        self.capacity = capacity
    
    def is_empty(self):
        return self.top_index == -1
    
    def is_full(self):
        return self.top_index == self.capacity - 1
    
    def push(self, item):
        if self.is_full():
            raise OverflowError("Stack is full")
        self.top_index += 1
        self.stack[self.top_index] = item
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        item = self.stack[self.top_index]
        self.top_index -= 1
        return item
    
    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.stack[self.top_index]
    
    def size(self):
        return self.top_index + 1

# Example usage
stack = ArrayStack()
stack.push(10)
stack.push(20)
stack.push(30)
print(stack.pop())   # Output: 30
print(stack.peek())  # Output: 20
