# Quick Start Guide

## Running the Project

### Individual Algorithms

Test each search algorithm separately:

```bash
# Linear Search
python3 linear_search.py

# Binary Search (on sorted arrays)
python3 binary_search_sorted_array.py

# Binary Search Tree
python3 binary_search_tree.py

# Red-Black Tree
python3 red_black_tree.py
```

### Complete Comparison

Run all algorithms together for comparison:

```bash
python3 run_all_comparisons.py
```

## Expected Output

Each algorithm will test performance with input sizes: 10, 50, 100, 5000, 10000, and 100000 elements.

Sample output format:
```
For 1000 elements:
Element 12345 found at index 567.
Running time using [Algorithm]: 0.0001234567 seconds
```

## Understanding Results

- **Smaller times = Better performance**
- **Linear Search**: Performance degrades linearly with input size
- **Binary Search**: Logarithmic performance, very efficient for sorted data  
- **BST**: Good average performance, can degrade if tree becomes unbalanced
- **Red-Black Tree**: Guaranteed logarithmic performance due to self-balancing

## Troubleshooting

- **Command not found**: Use `python3` instead of `python`
- **Import errors**: Make sure you're in the project directory
- **Performance variations**: Results may vary between runs due to random data generation