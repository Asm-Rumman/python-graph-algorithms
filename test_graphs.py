import unittest

from graphs import bfs, dfs, dijkstra, shortest_path_length

G = {"A": ["B", "C"], "B": ["D"], "C": ["D", "E"], "D": ["F"], "E": ["F"], "F": []}


class GraphTests(unittest.TestCase):
    def test_bfs(self):
        self.assertEqual(bfs(G, "A"), ["A", "B", "C", "D", "E", "F"])

    def test_dfs(self):
        self.assertEqual(dfs(G, "A"), ["A", "B", "D", "F", "C", "E"])

    def test_shortest_path(self):
        self.assertEqual(shortest_path_length(G, "A", "F"), 3)
        self.assertEqual(shortest_path_length(G, "F", "A"), -1)

    def test_dijkstra(self):
        roads = {"A": [("B", 4), ("C", 1)], "C": [("B", 2), ("D", 7)], "B": [("D", 1)], "D": []}
        self.assertEqual(dijkstra(roads, "A"), {"A": 0, "C": 1, "B": 3, "D": 4})

    def test_single_node(self):
        self.assertEqual(bfs({"X": []}, "X"), ["X"])


if __name__ == "__main__":
    unittest.main()
