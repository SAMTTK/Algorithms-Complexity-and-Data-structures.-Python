class Stack:
    def __init__(self, size=10):
        self.size = size
        self.stack = []  # Python list to hold stack items
        self.top = -1    # Python list indexing starts at 0, so -1 indicates an empty stack

    def push(self, e):
        if len(self.stack) < self.size:  # Check if stack is not full
            self.stack.append(e)
            self.top += 1
        else:
            print("Stack overflow")  # Optionally handle overflow

    def pop(self):
        if self.top!=-1:
            topel = self.stack[self.top]
            self.stack.pop(topel)
            self.top-=1  
            return topel  
        else:
            print('stack is empty')

    def is_empty(self):
        if self.top!=-1:
            return False
        else:
            return True

    def clear(self):
        self.stack.clear
        self.top = -1

    def current_size(self):
        return self.top+1


fat = Stack()
fat.push(3)
fat.push(2)
fat.push(8)
fat.push(3)
fat.push(2)
fat.push(8)
fat.push(3)
fat.push(2)
print(fat.stack)
print(fat.current_size())
print(fat.pop())
print(fat.top)
print(fat.pop())
print(fat.top)
print(fat.pop())
print(fat.top)
print(fat.pop())
print(fat.top)
print(fat.pop())
print(fat.pop())
print(fat.is_empty())
print(fat.current_size())
print(fat.stack)
fat.clear()
print(fat.is_empty())
