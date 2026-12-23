class Stack:
    def __init__(self):
        self._items = []

    def empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def top(self):
        return self._items[-1]

    def pop(self):
        self._items.pop()

    def push(self, x):
        self._items.append(x)


class Queue:
    def __init__(self):
        self._items = []

    def empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)

    def front(self):
        return self._items[0]

    def back(self):
        return self._items[-1]

    def enqueue(self, x):
        self._items.append(x)

    def dequeue(self):
        return self._items.pop(0)