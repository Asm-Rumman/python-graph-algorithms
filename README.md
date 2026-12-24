# python-graph-algorithms

Small, readable Python implementations of breadth-first search, depth-first search, a fewest-edges path finder and Dijkstra's shortest path algorithm. A learning demo, not a library.

## What is inside

- `graphs.py`: the four algorithms, using plain dictionaries as adjacency lists
- `test_graphs.py`: unit tests (standard library `unittest`, no installs needed)

## Run it

<pre>
python3 graphs.py
python3 -m unittest -v
</pre>

Example output (described): the demo prints the BFS order A, B, C, D, E, F, the DFS order A, B, D, F, C, E, the fewest edges from A to F (3) and the cheapest costs from A on a small road map: B costs 3, C costs 1 and D costs 4.

## Notes

- Dijkstra here assumes non-negative weights.
- DFS is iterative, so deep graphs do not hit Python's recursion limit.
