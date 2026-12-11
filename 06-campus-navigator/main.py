"""
Task 6 - Campus Navigator              (Lecture slide 102)
Algorithm : Dijkstra's shortest path (greedy)
Greedy rule: always settle the CLOSEST unsettled building,
             then try to improve its neighbours through it.
             Weights must be >= 0.

Input : campus map (lecture graph), start building, target building
Output: shortest path + distance
Cost  : O((V + E) log V) with a min-heap
Usage : python main.py [START] [TARGET]      e.g. python main.py A F
"""
import heapq
import sys

BUILDINGS = {
    "A": "Server Room", "B": "Lab 1", "C": "Lab 2",
    "D": "Hall 1", "E": "Hall 2", "F": "Library",
}

# undirected edges: (from, to, distance)
EDGES = [
    ("A", "B", 4), ("A", "C", 3), ("B", "C", 2),
    ("B", "D", 7), ("C", "D", 5), ("C", "E", 8),
    ("D", "E", 2), ("D", "F", 6), ("E", "F", 3),
]


def build_graph(edges):
    graph = {}
    for u, v, w in edges:
        graph.setdefault(u, []).append((v, w))
        graph.setdefault(v, []).append((u, w))
    return graph


def dijkstra(graph, source):
    dist = {n: float("inf") for n in graph}
    parent = {source: None}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)          # closest unsettled node
        if d > dist[u]:
            continue                        # old entry, already improved
        for v, w in graph[u]:
            if d + w < dist[v]:             # relax the edge
                dist[v] = d + w
                parent[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, parent


def path_to(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


def main():
    start = sys.argv[1].upper() if len(sys.argv) > 1 else "A"
    target = sys.argv[2].upper() if len(sys.argv) > 2 else "F"
    graph = build_graph(EDGES)
    if start not in graph or target not in graph:
        sys.exit(f"Unknown building. Choose from: {', '.join(graph)}")

    print("=== Task 6: Campus Navigator (Dijkstra) ===\n")
    dist, parent = dijkstra(graph, start)

    print(f"Shortest distance from {start} ({BUILDINGS[start]}) to every building:")
    for n in sorted(dist):
        print(f"  {n} {BUILDINGS[n]:<12} {dist[n]:>3}   via {' -> '.join(path_to(parent, n))}")

    route = path_to(parent, target)
    print(f"\nBest route {start} -> {target}: {' -> '.join(BUILDINGS[n] for n in route)}")
    print(f"Distance: {dist[target]}")

    if (start, target) == ("A", "F"):
        assert dist["F"] == 13 and route == ["A", "C", "D", "E", "F"]
        print("\nSelf-check passed: A to F = 13 through A, C, D, E, F (same as the lecture).")


if __name__ == "__main__":
    main()
