"""
Comprehensive comparison of all search algorithms.
Runs all four search algorithms and compares their performance.
"""

import time
import random
from linear_search import linear_search
from binary_search_sorted_array import binary_search, create_sorted_list_in_random
from binary_search_tree import Binary_search_tree
from red_black_tree import RedBlackTree


def compare_all_algorithms(input_sizes=[10, 50, 100, 1000, 5000, 10000]):
    """
    Compare all search algorithms across different input sizes.
    
    Args:
        input_sizes: List of input sizes to test
    """
    print("=" * 80)
    print("SEARCH ALGORITHMS PERFORMANCE COMPARISON")
    print("=" * 80)
    
    results = []
    
    for size in input_sizes:
        print(f"\n--- Testing with {size} elements ---")
        
        # Generate test data
        unsorted_array = [random.randint(1, 1000000) for _ in range(size)]
        sorted_array = create_sorted_list_in_random(size, 1, 1000000)
        search_element = random.choice(sorted_array)
        
        # 1. Linear Search
        _, linear_time = linear_search(unsorted_array, search_element)
        
        # 2. Binary Search
        _, binary_time = binary_search(sorted_array, search_element)
        
        # 3. Binary Search Tree
        bst = Binary_search_tree()
        for val in sorted_array:
            bst.insert(val)
        
        start_time = time.time()
        bst.search(search_element)
        bst_time = time.time() - start_time
        
        # 4. Red-Black Tree
        rbt = RedBlackTree()
        for val in sorted_array:
            rbt.insert(val)
            
        start_time = time.time()
        rbt.search(search_element)
        rbt_time = time.time() - start_time
        
        # Display results
        print(f"Linear Search:     {linear_time:.10f} seconds")
        print(f"Binary Search:     {binary_time:.10f} seconds") 
        print(f"BST Search:        {bst_time:.10f} seconds")
        print(f"Red-Black Tree:    {rbt_time:.10f} seconds")
        
        results.append({
            'size': size,
            'linear': linear_time,
            'binary': binary_time,
            'bst': bst_time,
            'rbt': rbt_time
        })
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY TABLE")
    print("=" * 80)
    print(f"{'Size':<8} {'Linear':<12} {'Binary':<12} {'BST':<12} {'Red-Black':<12}")
    print("-" * 60)
    
    for result in results:
        print(f"{result['size']:<8} {result['linear']:<12.8f} {result['binary']:<12.8f} "
              f"{result['bst']:<12.8f} {result['rbt']:<12.8f}")
    
    print("\n" + "=" * 80)
    print("Performance Analysis:")
    print("- Binary Search is typically fastest for sorted data")
    print("- Tree structures show consistent O(log n) performance") 
    print("- Linear search performance degrades linearly with input size")
    print("- Red-Black trees guarantee balanced performance")
    print("=" * 80)


if __name__ == "__main__":
    compare_all_algorithms()