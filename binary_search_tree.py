"""
Binary Search Tree Implementation

This module implements a Binary Search Tree with search functionality
and measures its performance across different input sizes.

Time Complexity: O(log n) average, O(n) worst case
Space Complexity: O(n)
"""

import random
import time


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class Binary_search_tree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        y = None
        x = self.root

        while x is not None:
            y = x
            if new_node.value < x.value:
                x = x.left
            else:
                x = x.right

        if y is None:
            self.root = new_node 
        elif new_node.value < y.value:
            y.left = new_node
        else:
            y.right = new_node

# Creat to implement for searching a key in BST
    def search(self, value):
        return self._search(value, self.root)

    def _search(self, value, node):
        if node is None:
            return False
        elif value == node.value:
            return True
        elif value < node.value:
            return self._search(value, node.left)
        else:
            return self._search(value, node.right)
        
        

# Implement function to check if the tree is a BST  
    def check_BST(self, root, min_value=float('-inf'), max_value=float('inf')):
        if root is None:
            return True
        
        if root.value < min_value or root.value > max_value:
            return False
        
        return (self.check_BST(root.left, min_value, root.value - 1) and
                self.check_BST(root.right, root.value + 1, max_value))

def measure_running_time(input_size):
    bst = Binary_search_tree()
    values = [random.randint(1, 1000000) for _ in range(input_size)]
    
    # First, insert all values into the tree
    for value in values:
        bst.insert(value)
    
    # Then measure search time for a random element from the tree
    search_element = random.choice(values)
    start_time = time.time()
    bst.search(search_element)
    running_time = time.time() - start_time

    return running_time

if __name__ == "__main__":
    for input_size in [10, 50, 100, 5000, 10000, 100000]:
        running_time = measure_running_time(input_size)
        print(f"For {input_size} elements:")
        print(f"Running time using Binary search tree: {running_time:.10f} seconds")
        print()