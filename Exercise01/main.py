class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def sorted_merge(self, other):
        dummy = Node(0)
        tail = dummy
        a = self.head
        b = other.head

        while a and b:
            if a.data <= b.data:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next

        if a:
            tail.next = a
        elif b:
            tail.next = b

        merged_list = LinkedList()
        merged_list.head = dummy.next
        return merged_list

    def insertion_sort(self):
        sorted_list = LinkedList()
        current = self.head

        while current:
            next_node = current.next
            sorted_list.sorted_insert(current)
            current = next_node

        self.head = sorted_list.head

    def sorted_insert(self, new_node):
        if not self.head or self.head.data >= new_node.data:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            while current.next and current.next.data < new_node.data:
                current = current.next
            new_node.next = current.next
            current.next = new_node
    
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Приклад використання:
if __name__ == "__main__":  
    ll = LinkedList()
    ll.append(3)
    ll.append(1)
    ll.append(4)
    ll.append(2)

    print("Original list:")
    ll.print_list()

    ll.reverse()
    print("Reversed list:")
    ll.print_list()

    ll.insertion_sort()
    print("Sorted list:")
    ll.print_list()

    ll2 = LinkedList()
    ll2.append(5)
    ll2.append(0)
    ll2.append(6)

    ll2.insertion_sort()
    print("Second sorted list:")
    ll2.print_list()

    merged_ll = ll.sorted_merge(ll2)
    print("Merged sorted list:")
    merged_ll.print_list()  