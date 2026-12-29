# Data Structures Guide

This guide summarizes when to use the structures implemented in `solutions/`.

| Structure | Typical operation | Typical complexity |
|---|---|---:|
| Stack | push / pop | O(1) |
| Queue | enqueue / dequeue | O(1) |
| Heap | push / pop minimum | O(log n) |
| Hash map | lookup / insert | O(1) average |
| Fenwick tree | point update / prefix sum | O(log n) |
| Segment tree | point update / range query | O(log n) |
| Trie | insert / prefix lookup | O(L) |
| Union-find | connectivity query | near O(1) amortized |

## Choosing a structure

- Use a stack for nested syntax, undo operations, and depth-first traversal.
- Use a queue for breadth-first traversal and first-in-first-out processing.
- Use a heap when repeatedly selecting the smallest or largest available item.
- Use a Fenwick tree for compact prefix and range-sum queries with point updates.
- Use a segment tree when the query operation is more general or needs custom aggregation.
- Use a trie for many string-prefix queries.

Complexities assume conventional implementations and, where relevant, average-case hash-table behavior.
