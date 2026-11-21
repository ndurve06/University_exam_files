#Question 1: Selection Sort find smallest first 
def selection_sort(my_array): # O(n^2) complexity
    n = len(my_array)
    for i in range(n):
        min = i
        for j in range(i+1, n):
            if my_array[j] < my_array[min]:
                min = j   
        my_array[i], my_array[min] = my_array[min], my_array[i]
    
    return my_array

#Question 2: Insertion Sort first item is like pivot, move nums around it
def insertion_sort(my_array): # O(n) --> O(n^2) complexity
    n = len(my_array)
    for i in range(1, n):
        insert = i
        current = my_array[i]
        for j in range(i - 1, -1, -1):
            if my_array[j] > current:
                my_array[j + 1] = my_array[j]
                insert = j
            else:
                break
        my_array[insert] = current
    
    return my_array

#Question 3: Bubble Sort
def bubble_sort(my_array): # O(n) --> O(n^2) complexity
    n = len(my_array)
    for i in range(n - 1):
        swap = True
        #swap = False
        for j in range(n - 1 - i):
            if my_array[j] > my_array[j + 1]:
                my_array[j], my_array[j + 1] = my_array[j + 1], my_array[j]
                swap = True
        if not swap:
            break
    
    return my_array

def bubble_sort_flag(my_array):
    n = len(my_array)
    sorted = False

    while not sorted:
        sorted = True
        for i in range(n - 1):
            if my_array[i] > my_array[i+1]:
                my_array[i], my_array[i + 1] = my_array[i + 1], my_array[i]
                sorted = False
        n-= 1

    return my_array

#Question 4: Linear Search # O(n) 
def linear_search(k, arr):
    for n in arr:
        if n == k:
            return True
    return False

#Question 5: Binary Search for a sorted array - iterative # O (logn)
def binary_search_iterative(k, arr):
    start = 0
    end = len(arr) - 1
    while start <= end:
        midpoint = (start + end) // 2
        if arr[midpoint] < k:
            start = midpoint + 1
        elif arr[midpoint] > k:
            end = midpoint - 1
        else:
            return True
    return False

#Question 6: Binary Search for a sorted array - recursive
def binary_search_recursive(k, arr):
    return binary_search_recursive_loop(arr, 0, len(arr) - 1, k)

def binary_search_recursive_loop(arr, start, end, k):
    if start <= end:
        midpoint = (start + end) // 2
        if arr[midpoint] < k:
            return binary_search_recursive_loop(arr, midpoint + 1, end, k)
        elif arr[midpoint] > k:
            return binary_search_recursive_loop(arr, midpoint - 1, end, k)
        else:
            return True
    return False

#Question 7: Ternary Sort for a sorted array
def ternary_search(k, arr):
    return ternary_search_loop(arr, 0, len(arr) - 1, k)

def ternary_search_loop(arr, start, end, k):
    if start <= end:
        first_third = (end - start) // 3  + start
        second_third = end - (end - start) // 3  
        if arr[first_third] == k:
            return True
        elif arr[first_third] > k:
            return ternary_search_loop(arr, start, first_third - 1, k)
        else:
            if arr[second_third] == k:
                return True
            elif arr[second_third] > k:
                return ternary_search_loop(arr, start, second_third -1, k)
            else:
                return ternary_search_loop(arr, second_third + 1, end, k)
    return False

#AI generated test cases:
arr1 = [1, 3, 5, 7, 9, 11, 13] #true
print(ternary_search(7, arr1))

arr2 = [1, 3, 5, 7, 9, 11, 13] #true
print(ternary_search(1, arr2))

arr3 = [1, 3, 5, 7, 9, 11, 13] #false
print(ternary_search(8, arr3))

arr4 = [10, 20, 30, 40, 50] #false
print(ternary_search(60, arr4))

#----

def bubble_sort(my_array): # O(n^2) complexity
    n = len(my_array)
    for i in range(n - 1):
        swap = True
        for j in range(n - 1 - i):
            if my_array[j] > my_array[j + 1]:
                my_array[j], my_array[j + 1] = my_array[j + 1], my_array[j]
                swap = True
        
        if not swap:
            break
    
    return my_array

def selection_sort(my_array): # O(n^2) complexity
    n = len(my_array)
    for i in range(n):
        min = i
        for j in range(i+1, n):
            if my_array[j] < my_array[min]:
                min = j   
        my_array[i], my_array[min] = my_array[min], my_array[i]
    
    return my_array

def insertion_sort(my_array): # O(n^2) complexity
    n = len(my_array)
    for i in range(1, n):
        insert = i
        current = my_array[i]
        for j in range(i - 1, -1, -1):
            if my_array[j] > current:
                my_array[j + 1] = my_array[j]
                insert = j
            else:
                break
        my_array[insert] = current
    
    return my_array
        
def quick_sort_main(my_array): # O(n log n) complexity

    def partition(my_array, low, high):
        pivot = my_array[high]
        i = low - 1

        for j in range(low, high):
            if my_array[j] <= pivot:
                i += 1
                my_array[i], my_array[j] = my_array[j], my_array[i]
        
        my_array[i + 1], my_array[high] = my_array[high], my_array[i + 1]

        return i + 1

    def quick_sort(my_array, low=0, high=None):
        if high is None:
            high = len(my_array) - 1

        if low < high:
            pivot = partition(my_array, low, high)
            quick_sort(my_array, low, pivot-1)
            quick_sort(my_array, pivot, high)

    quick_sort(my_array)
    return my_array

def counting_sort(my_array): # O(n^2) complexity
    if not my_array:
        return my_array
    
    highest = max(my_array)
    count = [0] * (highest + 1)

    for num in my_array:
        count[num] += 1

    my_array[:] = []

    for num, frequency in enumerate(count):
        my_array.extend ([num] * frequency)

    return my_array

def radix_sort(my_array): # O(n * k) complexity
    radix_array = [[] for i in range(10)]
    max_value = max(my_array)
    exp = 1

    while max_value // exp > 0:
        while len(my_array) > 0:
            value = my_array.pop()
            radix_index = (value // exp) % 10
            radix_array[radix_index].append(value)

        for i in radix_array:
            while len(i) > 0 :
                value = i.pop()
                my_array.append(value)

        exp *= 10

    return my_array

def merge_sort(my_array): # O(n * log n) Complexitity
    def merge(left, right):
        result = []
        i = j = 0 

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    if len(my_array) <= 1:
        return my_array

    mid = len(my_array) // 2
    left_half = my_array[:mid]
    right_half = my_array[mid:]
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    return merge(sorted_left, sorted_right)

example = [1,9,6,3,2]
#print(bubble_sort(example))
#print(selection_sort(example))
#print(insertion_sort(example))
#print(quick_sort_main(example))
#print(counting_sort(example))
#print(radix_sort(example))
print(merge_sort(example))