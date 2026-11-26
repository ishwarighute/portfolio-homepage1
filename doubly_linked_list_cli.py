class Node:
    """Doubly linked list node with prev and next links."""

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    """Doubly linked list supporting add, remove, and display operations."""

    def __init__(self):
        self.head = None
        self.tail = None

    def add_at_head(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def add_at_tail(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
            return
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def remove_by_value(self, target):
        current = self.head
        while current is not None:
            if current.data == target:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                return True
            current = current.next
        return False

    def display_forward(self):
        if self.head is None:
            return "List is empty."
        parts = []
        current = self.head
        while current is not None:
            parts.append(f"[{current.data}]")
            current = current.next
        return " <-> ".join(parts)

    def display_backward(self):
        if self.tail is None:
            return "List is empty."
        parts = []
        current = self.tail
        while current is not None:
            parts.append(f"[{current.data}]")
            current = current.prev
        return " <-> ".join(parts)


def print_menu():
    print("\n=== Doubly Linked List Manager ===")
    print("1. Add node at head")
    print("2. Add node at tail")
    print("3. Remove node by value")
    print("4. Display list (forward)")
    print("5. Display list (backward)")
    print("6. Exit")


def main():
    dll = DoublyLinkedList()
    while True:
        print_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            value = input("Enter value to add at head: ").strip()
            dll.add_at_head(value)
            print(f"Added '{value}' at head.")
        elif choice == "2":
            value = input("Enter value to add at tail: ").strip()
            dll.add_at_tail(value)
            print(f"Added '{value}' at tail.")
        elif choice == "3":
            value = input("Enter value to remove: ").strip()
            if dll.remove_by_value(value):
                print(f"Removed '{value}'.")
            else:
                print(f"Value '{value}' not found.")
        elif choice == "4":
            print("Forward :", dll.display_forward())
        elif choice == "5":
            print("Backward:", dll.display_backward())
        elif choice == "6":
            print("Exiting CLI.")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()