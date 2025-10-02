# Search Algorithms Comparison

A comprehensive implementation and performance comparison of fundamental search algorithms in Python.

## Overview

This project implements and compares four essential search algorithms:
- **Linear Search**: Sequential search through an array
- **Binary Search**: Efficient search in sorted arrays using divide-and-conquer
- **Binary Search Tree (BST)**: Tree-based search structure
- **Red-Black Tree**: Self-balancing binary search tree

## Features

- ✅ Complete implementations of all four search algorithms
- ⏱️ Performance timing and comparison across different input sizes
- 📊 Scalability testing from 10 to 100,000 elements
- 🔧 Modular code structure for easy understanding and modification

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/oliviaduyen/search-algorithms-comparison.git
cd search-algorithms-comparison
```

2. No additional installation required - all algorithms use Python's standard library.

## Usage

Run each algorithm individually:

```bash
# Linear Search
python linear_search.py

# Binary Search on Sorted Array
python binary_search_sorted_array.py

# Binary Search Tree
python binary_search_tree.py

# Red-Black Tree
python red_black_tree.py
```

Or run all comparisons:
```bash
python run_all_comparisons.py
```

## Algorithm Complexity

| Algorithm | Time Complexity (Average) | Time Complexity (Worst) | Space Complexity |
|-----------|---------------------------|-------------------------|------------------|
| Linear Search | O(n) | O(n) | O(1) |
| Binary Search | O(log n) | O(log n) | O(1) |
| Binary Search Tree | O(log n) | O(n) | O(n) |
| Red-Black Tree | O(log n) | O(log n) | O(n) |

## Sample Output

```
For 1000 elements:
Linear Search: 0.0001234567 seconds
Binary Search: 0.0000012345 seconds
BST Search: 0.0000023456 seconds
Red-Black Tree: 0.0000034567 seconds
```

## Project Structure

```
search-algorithms-comparison/
├── README.md
├── linear_search.py          # Linear search implementation
├── binary_search_sorted_array.py  # Binary search implementation
├── binary_search_tree.py     # BST implementation
├── red_black_tree.py        # Red-black tree implementation
├── run_all_comparisons.py   # Run all algorithms for comparison
├── requirements.txt         # Python dependencies (empty - no external deps)
└── LICENSE                  # MIT License
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Create a Pull Request

## Educational Purpose

This project was created for CSE 5311 (Design and Analysis of Algorithms) to demonstrate:
- Implementation of fundamental search algorithms
- Performance analysis and comparison
- Time complexity understanding
- Data structure design principles

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created as part of CSE 5311 coursework for algorithm analysis and comparison studies.