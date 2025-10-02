"""
Linear Search Algorithm Implementation

This module implements linear search algorithm and measures its performance
across different input sizes.

Time Complexity: O(n)
Space Complexity: O(1)
"""

import random
import time


def linear_search(array, element):
    """
    Perform linear search on an array.
    
    Args:
        array: List of elements to search through
        element: Element to search for
        
    Returns:
        tuple: (index, search_time) where index is the position of element
               (-1 if not found) and search_time is the time taken in seconds
    """
    start_time = time.time()
    for i in range(len(array)):
        if array[i] == element:
            end_time = time.time()
            return i, end_time - start_time
    end_time = time.time()
    return -1, end_time - start_time


if __name__ == "__main__":
    for input_size in [10, 50, 100, 5000, 10000, 100000]:

        # Use random generators to make inputs for algorithms
        array = [random.randint(1, 1000000) for _ in range(input_size)]
        print(f"For {input_size} elements:")
        element = random.choice(array)
        index, search_time = linear_search(array, element)

        if index != -1:
            print(f"Element {element} found at index {index}.")
        else:
            print(f"Element {element} not found in the array.")

        print(f"Running time using Linear search: {search_time:.10f} seconds")
        print()
