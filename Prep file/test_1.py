#Q1:
def selection_sort(my_array):
    n = len(my_array)
    for i in range(n):
        min = i
        for j in range(i+1, n):
            if my_array[j] < my_array[min]:
                min = j   
        my_array[i], my_array[min] = my_array[min], my_array[i]
        print(my_array)
    
    return my_array

q1_output = selection_sort([12, 5, 19, 3, 14, 9, 7, 18, 2])
#print(q1_output)
print("")
print("")

#Q2:
def binary_search(k, my_array):
    start = 0
    end = len(my_array) - 1
    while start <= end:
        midpoint = (start + end) // 2
        if my_array[midpoint] < k < my_array[midpoint + 1]:
            start = midpoint + 1
        elif my_array[midpoint] > k > my_array[midpoint + 1]:
            end = midpoint - 1
        else:
            if my_array[midpoint] == my_array[-1]:
                return -1
            return (my_array[midpoint], midpoint)
    return -1

target = 1000
print(binary_search(target, q1_output))
print("")
print("")

#Q3:
class Stack:

    def __init__(self):
        self.data = []
        self.head = 0
        self.tail = -1
        self.max_size = 15

    def push(self, new_value):
        if self.tail == self.max_size -1:
            raise OverflowError("Stack full")
        self.data.append(new_value)
        self.tail += 1

    def pop(self):
        if self.tail == -1:
            raise IndexError("Stack Empty")
        poped = self.data[-1]
        self.data.pop(-1)
        self.tail -= 1
        return poped

    def peek(self):
        if self.tail == -1:
            raise IndexError("Stack Empty")
        return self.data[-1]

    def length(self):
        return len(self.data)
    
    def next_greater_element(self, my_array):
        output = []
        for num in range(len(my_array)):
            self.push(my_array[num])
            print(self.data)
        

my_stack = Stack()
my_stack.next_greater_element([4, 5, 2, 25, 8])

