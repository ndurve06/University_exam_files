def builder(values):
    ll = SinglyLinkedList()
    for value in values:
        ll.insert(value)
    return ll

def to_list(ll):
    output, current = [], ll.head
    while current:
        output.append(current.data)
        current = current.next
    return output

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        if not self.head: # Special case: if list is empty
            self.head = new_node
        else:
            current = self.head
            while current.next: # traverse to the last node
                current = current.next
            current.next = new_node
    
    def split_list(self):
        even_ll = SinglyLinkedList()
        odd_ll = SinglyLinkedList()
        
        current  = self.head
        
        while current:
            if current.data % 2 == 0:
                even_ll.insert(current.data)
            else:
                odd_ll.insert(current.data)
            current = current.next
        
        print(f"Even: {to_list(even_ll)}")
        print(f"Odd: {to_list(odd_ll)}")
        
    
ll = builder([7, 12, 5, 8])
print(to_list(ll))
ll.split_list()

print()
ll2 = builder([10, 3, 6, 9, 2])
print(to_list(ll2))
ll2.split_list()

