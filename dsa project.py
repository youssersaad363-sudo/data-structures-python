# Class for a node in the linked list
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Class for the linked list depending on the node class
class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    # ---------- Insert ----------

    #Insert at the beginning of the linked list
    def insert_first(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    #Insert at the end of the linked list
    def insert_last(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.size += 1

    #Insert at a specific index in the linked list
    def insert_at(self, index, data):
        if index < 0 or index > self.size:
            print("Invalid index")
            return
        if index == 0:
            self.insert_first(data)
            return
        new_node = Node(data)
        current = self.head
        for _ in range(index - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self.size += 1

    # ---------- Remove ----------

    # Remove from the beginning of the linked list
    def remove_first(self):
        if self.head is None:
            print("List is empty")
            return None
        value = self.head.data
        self.head = self.head.next
        self.size -= 1
        return value

    # Remove from the end of the linked list
    def remove_last(self):
        if self.head is None:
            print("List is empty")
            return None
        if self.head.next is None:
            value = self.head.data
            self.head = None
            self.size -= 1
            return value
        current = self.head
        while current.next.next is not None:
            current = current.next
        value = current.next.data
        current.next = None
        self.size -= 1
        return value

    # Remove from a specific index in the linked list
    def remove_at(self, index):
        if index < 0 or index >= self.size:
            print("Invalid index")
            return None
        if index == 0:
            return self.remove_first()
        current = self.head
        for _ in range(index - 1):
            current = current.next
        value = current.next.data
        current.next = current.next.next
        self.size -= 1
        return value

    # ---------- Helpers ----------

    # Check if the linked list is empty
    def is_empty(self):
        return self.head is None

    # Peek at the first element in the linked list
    def peek_first(self):
        if self.head is None:
            return None
        return self.head.data

    # Display the linked list
    def display(self):
        current = self.head
        items = []
        while current is not None:
            items.append(str(current.data))
            current = current.next
        print(" -> ".join(items) + " -> None")

    # ---------- Even / Odd ----------

    # Get all even numbers in the linked list
    def get_even(self):
        result = []
        current = self.head
        while current is not None:
            if current.data % 2 == 0:
                result.append(current.data)
            current = current.next
        return result

    # Get all odd numbers in the linked list
    def get_odd(self):
        result = []
        current = self.head
        while current is not None:
            if current.data % 2 != 0:
                result.append(current.data)
            current = current.next
        return result

    # ---------- Max / Min ----------

    # Find the maximum value in the linked list
    def find_max(self):
        if self.head is None:
            return None
        max_value = self.head.data
        current = self.head.next
        while current is not None:
            if current.data > max_value:
                max_value = current.data
            current = current.next
        return max_value

    # Find the minimum value in the linked list 
    def find_min(self):
        if self.head is None:
            return None
        min_value = self.head.data
        current = self.head.next
        while current is not None:
            if current.data < min_value:
                min_value = current.data
            current = current.next
        return min_value

    # ---------- Sort (Bubble Sort) ----------

    # Sort the linked list using bubble sort
    def sort(self):
        if self.head is None:
            return
        swapped = True
        while swapped:
            swapped = False
            current = self.head
            while current.next is not None:
                if current.data > current.next.data:
                    current.data, current.next.data = current.next.data, current.data
                    swapped = True
                current = current.next


# ================= Stack (uses LinkedList) =================
class Stack:

    # Initialize the stack with an empty linked list
    def __init__ (self):
        self.items = LinkedList()

    # Push an element onto the stack
    def push(self, data):
        self.items.insert_first(data)

    # Pop an element from the stack
    def pop(self):
        return self.items.remove_first()

    # Peek at the top element of the stack
    def peek(self):
        return self.items.peek_first()

    # Check if the stack is empty
    def is_empty(self):
        return self.items.is_empty()

    # Display the stack
    def display(self):
        self.items.display()


# ================= Queue (uses LinkedList) =================
class Queue:

    # Initialize the queue with an empty linked list
    def __init__(self):
        self.items = LinkedList()

    # Enqueue an element into the queue
    def enqueue(self, data):
        self.items.insert_last(data)

    # Dequeue an element from the queue
    def dequeue(self):
        return self.items.remove_first()

    # Peek at the front element of the queue
    def peek(self):
        return self.items.peek_first()

    # Check if the queue is empty
    def is_empty(self):
        return self.items.is_empty()

    # Display the queue
    def display(self):
        self.items.display()


# ============================== Testing ================================

# Run the test cases (always True)
if __name__ == "__main__":

    #================ Testing Linked List =================
    print("=== Linked List ===")
    L = LinkedList()
    L.insert_first(5)
    L.insert_last(8)
    L.insert_last(3)
    L.insert_at(1, 10)
    L.insert_last(7)
    L.display()
    print("Even numbers:", L.get_even())
    print("Odd numbers:", L.get_odd())
    print("Max:", L.find_max())
    print("Min:", L.find_min())
    L.sort()
    print("After sort:")
    L.display()
    L.remove_first()
    L.remove_last()
    L.remove_at(1)
    print("After removing:")
    L.display()
    print()

    #================ Testing Stack =================
    print("=== Stack ===")
    S = Stack()
    S.push(1)
    S.push(2)
    S.push(5)
    S.push(3)
    S.display()
    print("Pop:", S.pop())
    print("Peek:", S.peek())
    S.display()
    print()

    #================ Testing Queue =================
    print("=== Queue ===")
    Q = Queue()
    Q.enqueue("A")
    Q.enqueue("B")
    Q.enqueue("D")
    Q.enqueue("C")
    Q.display()
    print("Dequeue:", Q.dequeue())
    print("Peek:", Q.peek())
    Q.display()