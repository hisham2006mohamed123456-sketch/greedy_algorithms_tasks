# Greedy Algorithms - Assignment (6 Tasks)

**Course:** Algorithms Analysis 2026 - Greedy Algorithms lecture
**Language:** Python 3 (no external libraries)

One project, six tasks. Each task is taken from one "Project ideas" slide of the lecture
and is a small, working implementation of that slide's algorithm.
Every program ends with a **self-check** (`assert`) that proves the answer, and tasks 4, 5 and 6
reproduce the exact numbers of the lecture examples.

| # | Task | Lecture slide | Algorithm | Greedy rule |
|---|------|:---:|-----------|-------------|
| 1 | [Smart Hall Booking](01-smart-hall-booking/main.py) | 21 | Activity Selection | Pick the request that finishes earliest |
| 2 | [Smart Study Planner](02-smart-study-planner/main.py) | 34 | Fractional Knapsack | Highest marks per hour first |
| 3 | [Huffman Tree Visualizer](03-huffman-tree-visualizer/main.py) | 49 | Huffman Coding | Merge the two least frequent nodes |
| 4 | [Grade Sheets Combiner](04-grade-sheets-combiner/main.py) | 63 | Optimal Merge Patterns | Merge the two smallest sheets |
| 5 | [Campus Cabling Planner](05-campus-cabling-planner/main.py) | 101 | Kruskal (MST) | Cheapest cable that makes no cycle |
| 6 | [Campus Navigator](06-campus-navigator/main.py) | 102 | Dijkstra | Settle the closest unsettled building |

## How to run

```bash
# run everything
python run_all.py

# or one task at a time
cd 01-smart-hall-booking && python main.py
```

Tasks 3 and 6 also accept input:

```bash
python 03-huffman-tree-visualizer/main.py "any text you like"
python 06-campus-navigator/main.py B F      # route from building B to building F
```

## Task details

### 1. Smart Hall Booking - slide 21
Doctors request hall slots `(start, finish)`. The system books the **largest number of lectures with no overlap**.
Sort by finish time, then take every request that starts after the last accepted one ends.
Complexity `O(n log n)`. Sample result: **4 lectures booked** out of 8 requests.

### 2. Smart Study Planner - slide 34
Each topic has the hours it needs and the marks it gives. With a limited number of hours, study topics by
**marks per hour**, and split the last topic if it does not fit (that is why it is *fractional*).
Complexity `O(n log n)`. Sample result: 10 hours -> **50 marks** (Graphs 3h, Greedy 4h, DP 3h).

### 3. Huffman Tree Visualizer - slide 49
Counts character frequencies, builds the Huffman tree with a min-heap, **draws the tree in the terminal**,
prints the code table, encodes the text and reports the saving. It also decodes the bits back to prove it is lossless.
Sample result: `abracadabra alakazam` 160 bits -> **55 bits (65.6% saved)**.

### 4. Grade Sheets Combiner - slide 63
Sheet sizes `4, 6, 9, 2, 3` (the lecture example). Always merge the two smallest sheets:
`2+3=5`, `4+5=9`, `6+9=15`, `9+15=24`. Total copy cost = **53**.

### 5. Campus Cabling Planner - slide 101
The lecture's 6 buildings (A-F) and 9 possible cables. Kruskal sorts cables by cost and uses **Union-Find**
to skip any cable that would create a cycle. Result: **5 cables, total cost 15**.

### 6. Campus Navigator - slide 102
Same campus map. Dijkstra with a min-heap gives the shortest distance from the start building to all others
and rebuilds the path. Result: **A -> F = 13** through `A, C, D, E, F`.

## Project structure

```
greedy-algorithms-tasks/
├── README.md
├── run_all.py
├── 01-smart-hall-booking/main.py
├── 02-smart-study-planner/main.py
├── 03-huffman-tree-visualizer/main.py
├── 04-grade-sheets-combiner/main.py
├── 05-campus-cabling-planner/main.py
└── 06-campus-navigator/main.py
```
