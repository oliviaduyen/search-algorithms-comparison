"""
Binary Search Algorithm Implementation

This module implements binary search algorithm on sorted arrays and measures 
its performance across different input sizes.

Time Complexity: O(log n)
Space Complexity: O(1)
"""

import random
import time


# Function to generate a sorted list of random numbers 
# in a given range with unique elements
def create_sorted_list_in_random(num, start = 1, end = 1000000):
	array = []
	target = random.randint(start, end)
	
	for x in range(num):
		while target in array:
			target = random.randint(start, end)
		array.append(target)
	array.sort()
	return array

    # Implementation of binary search
def binary_search(array, element):
    start_time = time.time()
    left, right = 0, len(array) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if array[mid] == element:
            end_time = time.time()
            return mid, end_time - start_time
        elif array[mid] < element:
            left = mid + 1
        else:
            right = mid - 1
    end_time = time.time()
    return -1, end_time - start_time


if __name__ == "__main__":
    for input_size in [10, 50, 100, 5000, 10000, 100000]:
        arr = create_sorted_list_in_random(input_size, 1, 1000000)
        
        print(f"For {input_size} elements:")
        element = random.choice(arr)
        index, search_time = binary_search(arr, element)

        if index != -1:
            print(f"Element {element} found at index {index}.")
        else:
            print(f"Element {element} not found in the array.")

        print(f"Running time using Binary search in sorted array: {search_time:.10f} seconds")
        print()