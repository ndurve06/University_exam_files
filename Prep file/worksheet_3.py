from random import sample

class Recursion():

    def __init__(self):
        self.data = []
        self.max_size = 10

    def initialise(self):
        self.data = sample(range(1, 3 * self.max_size), self.max_size)

    def print_info(self):
        print(f"Size of array is: {len(self.data)}")
        print(f"Before sorting, array is: {self.data}")

    def fibonacci_interative(self, n): # O(n) - more efficient
        if n < 1:
            raise ValueError("n must be a positive integer")
        f1 = f2 = 1
        out = -1
        if n == 1 or n == 2:
            return f1
        for i in range(3, n + 1):
            f1, f2 = f2, f1 + f2
            print(f"The {str(i)} th Fibonacci number is {str(f2)}")
        return out 

    def fibonacci_recursive(self, n): # O(2^n)
        if n < 1:
            raise ValueError("n must be a positive integer")
        if n == 1 or n == 2:
            return 1
        else:
            return self.fibonacci_recursive(n - 1) + self.fibonacci_recursive(n - 2)

    def gcd(self, n, m):
        if n == m:
            return n
        elif n < m:
            return self.gcd(m - n, n)
        else:
            n, m = m, n
            return self.gcd(m - n, n)
            #return self.gcd(n - m, m)
    
    def merge_sort(self):
        self._merge_sort(self.data, 0, len(self.data) - 1)
        print(f"After applying the merge sort: {str(self.data)}")

    def _merge_sort(self, my_array, start, end):
        if start >= end:
            return
        mid = (end - start) // 2 + start
        self._merge_sort(my_array, start, mid) 
        self._merge_sort(my_array, mid + 1, end)
        self._merge(my_array,start, mid, end)

    def _merge(self, my_array, start, mid, end):
        temp =[]
        p1 = start 
        p2 = mid + 1
        while p1 <= mid and p2 <= end:
            if my_array[p1] < my_array[p2]:
                temp.append(my_array[p1])
                p1 += 1
            else:
                temp.append(my_array[p2])
                p2 += 1
        while p1 <= mid:
            temp.append(my_array[p1])
            p1 += 1
        while p2 <= end:
            temp.append(my_array[p2])
            p2 += 1
        for i in range(len(temp)):
            my_array[start + i] = temp[i]

    def quick_sort(self):
        self._quick_sort(self.data, 0, len(self.data) - 1)
        print(f"After applying quick sort, the array is {str(self.data)}")

    def _quick_sort(self, my_array, start, end):
        if start < end:
            pivot = self._partition(my_array, start, end)
            self._quick_sort(my_array, start, pivot - 1)
            self._quick_sort(my_array, pivot + 1, end)

    def _partition(self, my_array, start, end):
        pivot = my_array[end]
        i = start
        for j in range(start, end):
            if my_array[j] < pivot:
                my_array[j], my_array[i] = my_array[i], my_array[j]
                i += 1
        my_array[end], my_array[i] = my_array[i], my_array[end]        
        return i 

    def palindrome(self, string):
        if len(string) == 0 or len(string) == 1:
            return True
        elif string[0] != string[-1]:
            print(f"First character is {string[0]}")
            print(f"Last character is {string[-1]}")
            return False
        else:
            return self.palindrome(string[1: -1])

    #new code:

    def power(self, x, n): # O(n)
        if n == 0:
            return 1
        return x * self.power(x, n-1)

    def power_fast(self, x, n):  # O(log n)
        if n < 0:
            raise ValueError("n must be a non-negative integer")
        if n == 0:
            return 1
        half = self.power_fast(x, n // 2)
        if n % 2 == 0:
            return half * half
        return half * half * x

    def binary_search(self, my_array, target):
        return self._binary_search(my_array, target, 0, len(my_array) - 1)

    def _binary_search(self, my_array, target, low, high):  # O(log n)
        if low > high:
            return -1
        mid = (high - low) // 2 + low
        if my_array[mid] == target:
            return mid
        elif my_array[mid] < target:
            return self._binary_search(my_array, target, mid + 1, high)
        else:
            return self._binary_search(my_array, target, low, mid - 1)

    def hanoi(self, n, source, target, spare):  # O(2^n)
        if n == 0:
            return 0
        moves = self.hanoi(n - 1, source, spare, target)
        print(f"Move disc {n} from {source} to {target}")
        moves += 1
        moves += self.hanoi(n - 1, spare, target, source)
        return moves

    def quick_select(self, k):
        if k < 0 or k >= len(self.data):
            raise ValueError("k is out of range")
        return self._quick_select(self.data, 0, len(self.data) - 1, k)

    def _quick_select(self, my_array, start, end, k):  # O(n) average, O(n^2) worst
        if start == end:
            return my_array[start]
        pivot = self._partition(my_array, start, end)
        if k == pivot:
            return my_array[pivot]
        elif k < pivot:
            return self._quick_select(my_array, start, pivot - 1, k)
        else:
            return self._quick_select(my_array, pivot + 1, end, k)

    def permutations(self, string):  # O(n * n!)
        if len(string) <= 1:
            return [string]
        result = []
        for i in range(len(string)):
            first = string[i]
            rest = string[:i] + string[i + 1:]
            for perm in self.permutations(rest):
                result.append(first + perm)
        return result

    def tribonacci_recursive(self, n):  # O(3^n) upper bound
        if n < 1:
            raise ValueError("n must be a positive integer")
        if n == 1 or n == 2:
            return 0
        if n == 3:
            return 1
        return (self.tribonacci_recursive(n - 1)
                + self.tribonacci_recursive(n - 2)
                + self.tribonacci_recursive(n - 3))

    def merge_sort_desc(self):
        self.comparisons = 0
        self._merge_sort_desc(self.data, 0, len(self.data) - 1)
        print(f"After descending merge sort: {self.data}")
        return self.comparisons

    def _merge_sort_desc(self, my_array, start, end):
        if start >= end:
            return
        mid = (end - start) // 2 + start
        self._merge_sort_desc(my_array, start, mid)
        self._merge_sort_desc(my_array, mid + 1, end)
        self._merge_desc(my_array, start, mid, end)

    def _merge_desc(self, my_array, start, mid, end):
        temp = []
        p1 = start
        p2 = mid + 1
        while p1 <= mid and p2 <= end:
            self.comparisons += 1
            if my_array[p1] >= my_array[p2]:   # larger value goes first
                temp.append(my_array[p1])
                p1 += 1
            else:
                temp.append(my_array[p2])
                p2 += 1
        while p1 <= mid:
            temp.append(my_array[p1])
            p1 += 1
        while p2 <= end:
            temp.append(my_array[p2])
            p2 += 1
        for i in range(len(temp)):
            my_array[start + i] = temp[i]

    def palindrome_clean(self, string):
        return self._palindrome_clean(string, 0, len(string) - 1)

    def _palindrome_clean(self, s, left, right):  # O(n)
        if left >= right:
            return True
        if not s[left].isalnum():
            return self._palindrome_clean(s, left + 1, right)
        if not s[right].isalnum():
            return self._palindrome_clean(s, left, right - 1)
        if s[left].lower() != s[right].lower():
            return False
        return self._palindrome_clean(s, left + 1, right - 1)
    
my_array = Recursion()
"""my_array.fibonacci_interative(10)
print(my_array.fibonacci_recursive(10))

print("GCD:")
print(my_array.gcd(18, 27))
print(my_array.gcd(27, 18))

print("Merge sort:")
my_array.initialise()
my_array.print_info()
my_array.merge_sort()

print("Quick sort:")
my_array.initialise()
my_array.print_info()
my_array.quick_sort()

print("Palindrome")
str1 = "!_asddsa_!"
print(str(my_array.palindrome(str1)))
str2 = "aaa"
print(str(my_array.palindrome(str2)))
str3 = "abcdba"
print(str(my_array.palindrome(str3)))"""

#new code:
print(my_array.hanoi(3, "A", "C", "B"))
print(my_array.permutations("abc"))