# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at end
    def insert_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Insert at beginning
    def insert_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    # Insert at a given position
    def insert_middle(self, value, position):
        new_node = Node(value)

        temp = self.head
        for i in range(1, position - 1):
            if temp is None:
                return
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    # Display list
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    # Delete node at a given position
    def delete_position(self, position):
        if self.head is None:
            return

        if position == 1:
            self.head = self.head.next
            return

        temp = self.head
        for i in range(1, position - 1):
            temp = temp.next

        if temp.next:
            temp.next = temp.next.next

    # Search item by position
    def search_position(self, position):
        temp = self.head

        for i in range(1, position):
            if temp is None:
                return None
            temp = temp.next

        return temp.data if temp else None


# Main Program
ll = LinkedList()

# 1. Create list of 5 items
data = [52, 23, 24, 34, 34]
for item in data:
    ll.insert_end(item)

print("Original List:")
ll.display()

# 2. Insert 421 at beginning
ll.insert_beginning(421)

# 3. Insert 202 in the middle
ll.insert_middle(202, 4)

# 4. Insert 102 in the middle
ll.insert_middle(102, 5)

print("\nAfter Insertions:")
ll.display()

# 5. Read and display items
print("\nReading the List:")
ll.display()

# 6. Delete the 3rd item
ll.delete_position(3)

print("\nAfter Deleting 3rd Item:")
ll.display()

# 7. Search for the 4th item
print("\n4th Item in the List:", ll.search_position(4))
