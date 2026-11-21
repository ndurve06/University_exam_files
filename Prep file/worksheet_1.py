#Question 1: Queue using a list

class Queue:

    def __init__(self):
        self.data = []
        self.head = 0
        self.tail = -1
        self.max_size = 15

    def enqueue(self, new_value): # O(1)
        if self.tail == self.max_size -1:
            raise OverflowError("Queue full")
        self.data.append(new_value)
        self.tail += 1

    def dequeue(self): # O(n)
        if self.tail == -1:
            raise IndexError("Queue Empty")
        dequeued = self.data[0]
        self.data.pop(0)

        """temp = self.head
        while temp < self.tail:
            temp += 1 
            self.data[temp -1] = self.data[temp]"""

        self.tail -= 1
        return dequeued
        """
        if self.tail == self.head:
            self.data = []
            self.head = 0
            self.tail = 0
            raise IndexError("CQ empty")
        head_index = self.head % self.max_size
        dequeued = self.data.pop(head_index)
        self.head += 1
        return dequeued
        """

    def peek(self):
        if self.tail == -1:
            raise IndexError("Queue Empty")
        return self.data[0]

    def length(self):
        return len(self.data)

    #Question 3:
    def reverse(self):
        my_stack = Stack()
        # logic: dequeue to a stack, unstack to the original queue
        while self.length() > 0:
            value = self.dequeue()
            my_stack.push(value)

        while my_stack.length() > 0:
            value = my_stack.pop()
            self.enqueue(value)

        return self.data

#Question 2: Stack using a list

class Stack:

    def __init__(self):
        self.data = []
        self.head = 0
        self.tail = -1
        self.max_size = 15

    def push(self, new_value): # O(1)
        if self.tail == self.max_size -1:
            raise OverflowError("Stack full")
        self.data.append(new_value)
        self.tail += 1

    def pop(self): # O(1)
        if self.tail == -1:
            raise IndexError("Stack Empty")
        poped = self.data[-1]
        self.data.pop(-1)
        self.tail -= 1
        return poped

    def peek(self): # O(1)
        if self.tail == -1:
            raise IndexError("Stack Empty")
        return self.data[-1]

    def length(self):
        return len(self.data)

    #Question 5
    def remove_adjacent(self, value):
        result = ""
        for letter in value:
            if self.length() > 0 and self.peek() == letter:
                self.pop()
            else:
                self.push(letter)

        temp = Stack()
        while self.length() > 0:
            element = self.pop()
            temp.push(element)
        while temp.length() > 0:
            result = result + temp.pop()

        if result == "":
            return -1
        else:
            return result

    #Question 6
    def valid_brackets(self, value):
        valid_pairs = {
            ')': '(',
            '}': '{', 
            ']': '['
            }
        for sign in value:
            if sign in valid_pairs.values():
                self.push(sign)
            elif sign in valid_pairs:
                if self.length() == 0 or self.peek() != valid_pairs[sign]:
                    return False
                self.pop()

        return True
        #return self.length() == 0

#Question 3: Reverse a queue using stacks and queues
#New function reverse() in the queue class

#Question 4: Circular queue using a list

class CircularQueue():

    def __init__(self):
        self.data = []
        self.head = 0
        self.tail = 0
        self.max_size = 5

    def enqueue(self, new_value): # O(1)
        if self.tail - self.head == self.max_size:
            raise OverflowError("Circular Queue full")
        tail_index = self.tail % self.max_size
        self.tail += 1
        self.data.insert(tail_index, new_value)

    def dequeue(self): # O(1)
        if self.tail == self.head:
            self.data = []
            self.head = 0
            self.tail = 0
            raise IndexError("Circular Queue is empty")

        head_index = self.head % self.max_size
        self.head += 1
        dequeued = self.data[head_index]
        return dequeued

    def peek(self):
        if self.tail == self.head:
            raise IndexError("Circular Queue is empty")
        return self.data[self.head % self.max_size]

    def length(self):
        return self.tail - self.head

"""cq = CircularQueue()
for k in range(-10,10):
    cq.enqueue(k)
for i in range(10,20):
    cq.dequeue()
    cq.print_message()
    cq.print_all()"""

#Question 5: Remove adjacent duplicate letters from a string using a stack

"""s2 = Stack()
print(s2.remove_adjacent("dsallasg"))

s3 = Stack()
print(s3.remove_adjacent("abccbadd"))"""

#Question 6: Check whether brackets are valid using a Stack

s3 = Stack()
print("(abc) is valid? ", s3.valid_brackets("(abc)"))
s4 = Stack()
print("d[sa]l(g) is valid? ", s4.valid_brackets("d[sa]l(g)"))
s5 = Stack()
print("[a{b]c} is valid? ", s5.valid_brackets("[a{b]c}"))


