##SELECTION SORT 

# Selection sort is a simple sorting algorithm that works by repeatedly selecting the smallest (or largest) element from the unsorted portion of the list and swapping it with the first unsorted element. 
# The algorithm divides the input list into two parts: the sorted part at the beginning and the unsorted part at the end. 
# Initially, the sorted part is empty, and the unsorted part is the entire list. 
# The algorithm continues to select and swap elements until the entire list is sorted.

#COMPLEXITY 
#Time compeleity = O(n^2), for best worst and average case 
#Calculation (two loops nested) =  O(n) * O(n) = O(n^2)

#Space complexity = O(1) - in place algorithm

def selection_sort(arr):
    size = len(arr)
    for i in range(size):
        min = i 
        for j in range(i+1, len(size)):
            if arr[min] > arr[j]:
                arr[min], arr[j] = arr[j], arr[min]

# Examples
example1 = [5, 6, 1, 3]
selection_sort(example1)
print(example1)  # Output: [1, 3, 5, 6]

example2 = [5, 2, 8, 7, 4, 2, 9]
selection_sort(example2)
print(example2)  # Output: [2, 2, 4, 5, 7, 8, 9]