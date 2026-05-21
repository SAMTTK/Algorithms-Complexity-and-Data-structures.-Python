class CircularQueue:
    def __init__(self, size):
        self.capacity = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def enqueue(self, item):
        if self.is_full():
            print("Queue is full")
        else:
            if self.front == -1:
                self.front = 0
            self.rear = (self.rear + 1) % self.capacity
            self.queue[self.rear] = item

    def dequeue(self):
        pass # overwrite this with your code

    def is_empty(self):
        pass # overwrite this with your code
        
    def get_size(self):
        pass # overwrite this with your code

    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front


