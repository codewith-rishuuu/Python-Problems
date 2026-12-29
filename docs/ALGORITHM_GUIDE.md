# Algorithm Guide

This repository is organized as a learning reference. Each module in `solutions/`
contains small functions with docstrings and explicit input validation where useful.

## Topics

| Module | Concepts |
| --- | --- |
| arrays | Two Sum, rotation, Kadane's algorithm, merging |
| strings | Palindromes, anagrams, prefixes, character counts |
| searching | Linear search, binary search, lower and upper bounds |
| sorting | Bubble, insertion and selection sort |
| recursion | Factorial, Fibonacci, GCD and nested lists |
| stack_queue | LIFO stack and FIFO queue |
| linked_list | Append, prepend, search and delete |
| trees | Binary search tree insertion and traversal |
| graphs | BFS, DFS, reachability and components |
| sliding_window | Fixed and variable-size windows |
| two_pointers | Pair sum, subsequences and container area |
| dynamic_programming | Climbing stairs, coin change, LIS and grid paths |
| heaps | Kth largest, top-k frequency and k-way merge |
| backtracking | Subsets, permutations and combination sum |
| intervals | Merge, insert and meeting overlap checks |
| matrices | Transpose, multiplication and diagonal sums |
| bitwise | Set-bit counting, parity and XOR |
| hash_map | Anagram groups, frequency and consecutive sequences |

## Complexity reminders

- Binary search: O(log n) time on sorted input.
- Merge two sorted lists: O(n + m) time.
- Kadane's maximum subarray: O(n) time and O(1) extra space.
- BFS/DFS: O(V + E) time for adjacency-list graphs.
- Sliding-window scans: typically O(n) time.
- Heap selection: depends on k; Python's heap utilities are used where appropriate.

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests -v
```

The tests use only the Python standard library.
