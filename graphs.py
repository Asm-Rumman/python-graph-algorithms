"""Graph algorithms on a dictionary-based adjacency list: BFS, DFS and Dijkstra."""

import heapq
from collections import deque


def bfs(graph, start):
    """Return nodes in breadth-first order from start."""
    seen, order, queue = {start}, [], deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
    return order


def dfs(graph, start):
    """Return nodes in depth-first order (iterative, left neighbour first)."""
    seen, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        stack.extend(reversed(graph.get(node, [])))
    return order


def shortest_path_length(graph, start, goal):
    """Fewest edges from start to goal, or -1 if unreachable."""
    dist, queue = {start: 0}, deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            return dist[node]
        for neighbour in graph.get(node, []):
            if neighbour not in dist:
                dist[neighbour] = dist[node] + 1
                queue.append(neighbour)
    return -1


def dijkstra(weighted, start):
    """Cheapest cost from start to every reachable node. weighted[u] = [(v, cost), ...]."""
    best = {start: 0}
    heap = [(0, start)]
    while heap:
        cost, node = heapq.heappop(heap)
        if cost > best.get(node, float("inf")):
            continue
        for neighbour, weight in weighted.get(node, []):
            new_cost = cost + weight
            if new_cost < best.get(neighbour, float("inf")):
                best[neighbour] = new_cost
                heapq.heappush(heap, (new_cost, neighbour))
    return best


if __name__ == "__main__":
    campus = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": ["F"], "E": ["F"], "F": []}
    print("BFS from A:", bfs(campus, "A"))
    print("DFS from A:", dfs(campus, "A"))
    print("Edges A->F:", shortest_path_length(campus, "A", "F"))
    roads = {"A": [("B", 4), ("C", 1)], "C": [("B", 2), ("D", 7)], "B": [("D", 1)], "D": []}
    print("Dijkstra from A:", dijkstra(roads, "A"))
