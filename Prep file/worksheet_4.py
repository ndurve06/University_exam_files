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

    def search(self, data):
        current = self.head
        while current: # traverse and compare with the target data
            if current.data == data:
                return True
            current = current.next
        return False

    def delete(self, data):
        if not self.head: # Special case: list is empty
            return
        if self.head.data == data: # Special case: deleting head node
            self.head = self.head.next
            return
        current = self.head
        while current.next: # traverse and compare with the target data
            if current.next.data == data:
                current.next = current.next.next # delete the node
                return
            current = current.next

    def traverse(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def swap_nodes(self, a, b):
        temp = a.data
        a.data = b.data
        b.data = temp

    def bubble_sort(self):
        if self.head is None:
            return
        swapped = True # flag variable/indicator to stop earlier
        while swapped:
            swapped = False
            curr = self.head
            while curr.next:
                if curr.data > curr.next.data:
                    self.swap_nodes(curr, curr.next)
                    swapped = True
                curr = curr.next

    def reverse(self):
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def remove_nth_from_end(self, n):
        dummy = Node(0)
        dummy.next = self.head
        first = dummy
        second = dummy
        for _ in range(n + 1):
            first = first.next
        while first:
            first = first.next
            second = second.next
        second.next = second.next.next
        self.head = dummy.next

    def merge(self, ll1, ll2):
        ll3 = SinglyLinkedList()
        n1 = ll1.head
        n2 = ll2.head

        while n1 is not None and n2 is not None:
            if n1.data > n2.data:
                ll3.insert(n2.data)
                n2 = n2.next
            else:
                ll3.insert(n1.data)
                n1 = n1.next
        
        while n1 is not None:
            ll3.insert(n1.data)
            n1 = n1.next

        while n2 is not None:
            ll3.insert(n2.data)
            n2 = n2.next

        return ll3

    def merge_n(self, ll_list):
        if len(ll_list) == 0:
            return SinglyLinkedList()

        output = ll_list[0]

        for i in range(1, len(ll_list)):
            output = self.merge(output, ll_list[i])

        return output

    #remove all occurences
    def remove_all(self, value):
        dummy = Node(None)
        dummy.next = self.head
        current = dummy
        removed = 0 
        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                removed += 1
            else:
                current = current.next
        self.head = dummy.next
        return removed

    def find_cycle_start(self):
        slow = fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                slow = self.head
                while slow is not fast:
                    slow = slow.next
                    fast = fast.next
                return slow 
        return None

    def insert_at_index(self, value, index):
        new = Node(value)

        if index == 0:
            new.next = self.head
            self.head = new
            return

        current = self.head

        for i in range(index - 1):
            if current is None:
                raise IndexError("Index out of range")
            current = current.next

        new.next = current.next
        current.next = new

    def remove_at_index(self, index):
        dummy = Node(None)
        dummy.next = self.head
        current = dummy

        for i in range(index):
            current = current.next

        current.next = current.next.next
        self.head = dummy.next

    def remove_subsequent_duplicates(self, value):
        dummy = Node(None)
        dummy.next = self.head
        current = dummy
        found = False

        while current.next:
            if current.next.data == value:
                if found:
                    current.next = current.next.next
                else:
                    found = True
                    current = current.next
            else:
                current = current.next
        self.head = dummy.next

    def remove_duplicates(self): #act as a set creator
        dummy = Node(None)
        dummy.next = self.head
        current = dummy
        seen  = set()

        while current.next:
            if current.next.data in seen:
                current.next = current.next.next
            else:
                seen.add(current.next.data)
                current = current.next
        self.head = dummy.next

    def value_at_index(self, index):
        dummy = Node(None)
        dummy.next = self.head
        current = dummy

        current = self.head

        for i in range(index):
            current = current.next

        return current.data

    def find_middle_node(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    def merge_sort(self):
        self.head = self._merge_sort(self.head)

    def _merge_sort(self, head):
        if head is None or head.next is None:
            return head

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        right = slow.next
        slow.next = None

        left = self._merge_sort(head)
        right = self._merge_sort(right)

        return self._merge(left, right)

    def _merge(self, left, right):
        dummy = Node(None)
        tail = dummy

        while left and right:
            if left.data <= right.data:
                tail.next = left
                left = left.next
            else:
                tail.next = right
                right = right.next
            tail = tail.next

        if left:
            tail.next = left
        else:
            tail.next = right

        return dummy.next

lla = builder([10, 20, 30, 30, 35, 30, 40, 40])
print(to_list(lla))
lla.insert_at_index(15, 1)
print(to_list(lla))
lla.remove_at_index(2)
print(to_list(lla))
lla.remove_subsequent_duplicates(30)
print(to_list(lla))
lla.remove_duplicates()
print(to_list(lla))
print(lla.value_at_index(4))
print(lla.find_middle_node().data)


"""#remove all occurences:
ll1 = SinglyLinkedList()
ll1.insert(1)
ll1.insert(8)
ll1.insert(8)
ll1.insert(12)
ll1.remove_all(8)
ll1.traverse()
print(to_list(ll1))

#find cycle start
ll1 = SinglyLinkedList()
ll1.insert(1)
ll1.insert(2)
ll1.insert(3)
ll1.insert(4)
ll1.insert(5)
print(ll1.find_cycle_start())
nodes = []
current = ll1.head
while current:
    nodes.append(current)
    current = current.next
nodes[-1].next = nodes[2]
print(ll1.find_cycle_start().data)"""

"""ll1 = SinglyLinkedList()
ll1.insert(1)
ll1.insert(8)
ll1.insert(13)
ll1.insert(15)

ll2 = SinglyLinkedList()
ll2.insert(7)
ll2.insert(9)
ll2.insert(12)


ll3 = SinglyLinkedList()
ll3.insert(3)
ll3.insert(4)
ll3.insert(5)

ll4 = SinglyLinkedList()
ll4.insert(18)
ll4.insert(21)
ll4.insert(22)
ll4.insert(23)

output = ll1.merge_n([ll1, ll2, ll3, ll4])
print("Merge 4 linked lists")
output.traverse()"""

"""my_sll = SinglyLinkedList()
my_sll.insert(10)
my_sll.insert(20)
my_sll.insert(30)
print("Traversing the list:")
my_sll.traverse()
print("\nSearching for 20:", my_sll.search(20))
print("Searching for 40:", my_sll.search(40))
my_sll.delete(20)
print("\nTraversing the list after deleting 20:")
my_sll.traverse()

my_sll.insert(0)
my_sll.insert(50)
my_sll.insert(40)
my_sll.insert(20)
print("\nTraversing the list before sorting:")
my_sll.traverse()
print("\nTraversing the list after sorting:")
my_sll.bubble_sort()
my_sll.traverse()

print("\nBefore reversing:")
my_sll.traverse()
my_sll.reverse()
print("\nAfter reversing:")
my_sll.traverse()

n =3
print(f"\nBefore removing the {n}-th node from the end:")
my_sll.traverse()
my_sll.remove_nth_from_end(3)
print(f"\nAfter removing the {n}-th node from the end:")
my_sll.traverse()

list1 = SinglyLinkedList()
list1.insert(1)
list1.insert(4)
list1.insert(10)
list1.insert(0)
list1.bubble_sort()
list2 = SinglyLinkedList()
list2.insert(2)
list2.insert(5)
list2.insert(-3)
list2.insert(-6)
list2.bubble_sort()
print("\nList 1:")
list1.traverse()
print("\nList 2:")
list2.traverse()
print("\nMerged list:")
list3 = list1.merge(list1, list2)
list3.traverse()"""