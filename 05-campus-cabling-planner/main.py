"""
Task 5 - Campus Cabling Planner        (Lecture slide 101)
Algorithm : Kruskal's Minimum Spanning Tree (greedy)
Greedy rule: take the cheapest cable that does NOT create a cycle.
             Cycles are detected with Union-Find (disjoint sets).

Input : buildings + possible cables with costs (the lecture's 6 buildings)
Output: 5 cables with total cost 15
Cost  : O(E log E)
"""

BUILDINGS = {
    "A": "Server Room", "B": "Lab 1", "C": "Lab 2",
    "D": "Hall 1", "E": "Hall 2", "F": "Library",
}

# (building1, building2, cable cost)
CABLES = [
    ("A", "B", 4), ("A", "C", 3), ("B", "C", 2),
    ("B", "D", 7), ("C", "D", 5), ("C", "E", 8),
    ("D", "E", 2), ("D", "F", 6), ("E", "F", 3),
]


class UnionFind:
    def __init__(self, items):
        self.parent = {x: x for x in items}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False          # same group -> this cable would make a cycle
        self.parent[ra] = rb
        return True


def kruskal(nodes, edges):
    uf = UnionFind(nodes)
    chosen, total = [], 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):   # cheapest first
        if uf.union(u, v):
            chosen.append((u, v, w))
            total += w
            print(f"  [take] {u}-{v} cost {w}")
        else:
            print(f"  [skip] {u}-{v} cost {w}  (would create a cycle)")
        if len(chosen) == len(nodes) - 1:
            break
    return chosen, total


def main():
    print("=== Task 5: Campus Cabling Planner (Kruskal MST) ===\n")
    for k, v in BUILDINGS.items():
        print(f"  {k} = {v}")
    print("\nGoing through cables from cheapest to most expensive:")

    chosen, total = kruskal(BUILDINGS.keys(), CABLES)

    print(f"\nCables to install ({len(chosen)}):")
    for u, v, w in chosen:
        print(f"  {BUILDINGS[u]} <-> {BUILDINGS[v]}  : {w}")
    print(f"\nTotal cost: {total}")

    assert len(chosen) == 5 and total == 15
    print("Self-check passed: 5 cables, total cost 15 (same as the lecture).")


if __name__ == "__main__":
    main()
