# Data Structures and Algorithms: Complexity Cheat Sheet

| Technique | Typical time | Extra space | Notes |
| --- | --- | --- | --- |
| Linear search | O(n) | O(1) | Works on unsorted data |
| Binary search | O(log n) | O(1) | Requires sorted data |
| Bubble / insertion / selection sort | O(n^2) | O(n) here | Implementations return sorted copies |
| Merge sorted lists | O(n + m) | O(n + m) | Inputs are already sorted |
| BFS / DFS | O(V + E) | O(V) | Adjacency-list graph |
| Dijkstra | O((V + E) log V) | O(V) | Non-negative weights |
| Hash lookup | O(1) average | O(n) | Worst case can be slower |
| Heap push / pop | O(log n) | O(n) | Root is minimum in a min-heap |
| Sliding window | O(n) | O(1) or O(k) | Depends on stored state |
| Prefix-sum query | O(1) | O(n) preprocessing | Inclusive range helper |
| Union-Find | Near O(1) amortized | O(n) | Path compression + union by size |
| Trie lookup | O(L) | O(total characters) | L is query length |

## How to choose

- Use binary search when the data is sorted and you need repeated lookups.
- Use a hash map when you need fast average-case membership or frequency counts.
- Use a queue for BFS and a stack for iterative DFS.
- Use a heap when repeatedly selecting the smallest/largest item.
- Use prefix sums for many static range-sum queries.
- Use a sliding window for contiguous ranges with a moving boundary.
- Use Union-Find for dynamic connectivity in an undirected graph.
