"""
Red-Black Tree Implementation

This module implements a Red-Black Tree (self-balancing binary search tree)
with search functionality and measures its performance across different input sizes.

Time Complexity: O(log n) guaranteed
Space Complexity: O(n)
"""

import random
import time


class Node:
    def __init__(self, element, color='RED'):
        self.element = element
        self.parent = None
        self.left = None
        self.right = None
        self.color = color

class RedBlackTree:
    def __init__(self):
        self.nil = Node(None, color='BLACK')
        self.root = self.nil

    def insert(self, element):
        new_node = Node(element)
        new_node.parent = self.nil
        new_node.left = self.nil
        new_node.right = self.nil
        self._insert(new_node)

    def _insert(self, z):
        y = self.nil
        x = self.root
        while x != self.nil:
            y = x
            if z.element < x.element:
                x = x.left
            else:
                x = x.right
        z.parent = y
        if y == self.nil:
            self.root = z
        elif z.element < y.element:
            y.left = z
        else:
            y.right = z
        z.left = self.nil
        z.right = self.nil
        z.color = 'RED'
        self._insert_fixup(z)

    def _insert_fixup(self, z):
        while z.parent.color == 'RED':
            if z.parent == z.parent.parent.left:
                y = z.parent.parent.right
                if y.color == 'RED':
                    z.parent.color = 'BLACK'
                    y.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    z = z.parent.parent
                else:
                    if z == z.parent.right:
                        z = z.parent
                        self._left_rotate(z)
                    z.parent.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    self._right_rotate(z.parent.parent)
            else:
                y = z.parent.parent.left
                if y.color == 'RED':
                    z.parent.color = 'BLACK'
                    y.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    z = z.parent.parent
                else:
                    if z == z.parent.left:
                        z = z.parent
                        self._right_rotate(z)
                    z.parent.color = 'BLACK'
                    z.parent.parent.color = 'RED'
                    self._left_rotate(z.parent.parent)
        self.root.color = 'BLACK'

    def _left_rotate(self, x):
        y = x.right
        x.right = y.left
        if y.left != self.nil:
            y.left.parent = x
        y.parent = x.parent
        if x.parent == self.nil:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        y.left = x
        x.parent = y

    def _right_rotate(self, y):
        x = y.left
        y.left = x.right
        if x.right != self.nil:
            x.right.parent = y
        x.parent = y.parent
        if y.parent == self.nil:
            self.root = x
        elif y == y.parent.right:
            y.parent.right = x
        else:
            y.parent.left = x
        x.right = y
        y.parent = x

    def search(self, element):
        return self._search(self.root, element)

    def _search(self, x, element):
        if x == self.nil or x.element == element:
            return x
        if element < x.element:
            return self._search(x.left, element)
        return self._search(x.right, element)

def measure_running_time(input_size):
    red_black_tree = RedBlackTree()
    values = [random.randint(1, 1000000) for _ in range(input_size)]
    
    # First, insert all values into the tree
    for val in values:
        red_black_tree.insert(val)
    
    # Then measure search time for a random element from the tree
    search_element = random.choice(values)
    start_time = time.time()
    red_black_tree.search(search_element)
    running_time = time.time() - start_time

    return running_time

if __name__ == "__main__":
    for input_size in [10, 50, 100, 5000, 10000, 100000]:
        running_time = measure_running_time(input_size)
        print(f"For {input_size} elements:")
        print(f"Running time using Red-Black Tree: {running_time:.10f} seconds")
        print()
