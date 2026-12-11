"""
Task 4 - Grade Sheets Combiner         (Lecture slide 63)
Algorithm : Optimal Merge Patterns (greedy)
Greedy rule: always merge the TWO SMALLEST sheets first.

Input : sheet sizes (lecture example: 4, 6, 9, 2, 3)
Output: merge plan + total copy cost (the lecture answer is 53)
Cost  : O(n log n) with a min-heap
"""
import heapq

SHEETS = [4, 6, 9, 2, 3]


def optimal_merge(sizes):
    """Return (steps, total_cost); steps = [(a, b, merged_size)]."""
    heap = list(sizes)
    heapq.heapify(heap)

    steps, total = [], 0
    while len(heap) > 1:
        a = heapq.heappop(heap)      # smallest
        b = heapq.heappop(heap)      # second smallest
        merged = a + b               # cost of this merge = size of the result
        steps.append((a, b, merged))
        total += merged
        heapq.heappush(heap, merged)
    return steps, total


def main():
    print("=== Task 4: Grade Sheets Combiner (Optimal Merge Patterns) ===\n")
    print(f"Sheet sizes: {SHEETS}\n")

    steps, total = optimal_merge(SHEETS)
    for i, (a, b, m) in enumerate(steps, 1):
        print(f"  Step {i}: merge {a} + {b} = {m}   (cost {m})")

    print(f"\nTotal copy cost: {total}")
    assert total == 53
    print("Self-check passed: total cost = 53 (same as the lecture).")


if __name__ == "__main__":
    main()
