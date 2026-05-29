#BUBBLE SORT 
# Bubble sort is a simple sorting algorithm that repeatedly steps through the list, 
# compares adjacent elements and swaps them if they are in the wrong order. 
# The pass through the list is repeated until the list is sorted. 

# Main element of bubble sort to reduce iteration: 
# 1. using a flag to stop iterations when the list is already sorted 
# 2. reduce the number of iterations as the largest unsorted elements are in their correct positions

#Complexity 
# Time complexity: O(n^2) in the worst and average case, O(n) in the best case (when the list is already sorted)
# Space complexity: O(1) (in-place sorting algorithm)

def bubble_sort(arr):
    swap = False
    size = len(arr)
    for i in range(len(arr)):
        for index in range(size - i - 1):
            if arr[index] > arr[index + 1]:
                arr[index], arr[index + 1] = arr[index + 1], arr[index]
                swap = True
            
        if swap == False:
            break

# Example usage
example1 = [5, 6, 1, 3]
bubble_sort(example1)
print(example1)  # Output: [1, 3, 5, 6]

example2 = [5, 2, 8, 7, 4, 2, 9]
bubble_sort(example2)
print(example2)  # Output: [2, 2, 4, 5, 7, 8, 9]