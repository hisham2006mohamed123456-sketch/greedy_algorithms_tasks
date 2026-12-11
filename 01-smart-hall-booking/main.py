"""
Task 1 - Smart Hall Booking            (Lecture slide 21)
Algorithm : Activity Selection (greedy)
Greedy rule: always pick the request that FINISHES earliest
             among the ones that do not overlap with what we already booked.

Input : booking requests (doctor, start, finish)
Output: the largest set of requests with no overlap
Cost  : O(n log n)  (sorting dominates)
"""

# (doctor, subject, start, finish) - times are hours in 24h format
REQUESTS = [
    ("Dr. Ahmed",  "Algorithms",  8, 10),
    ("Dr. Mona",   "Databases",   9, 11),
    ("Dr. Sara",   "Networks",   10, 12),
    ("Dr. Khaled", "AI",          8, 13),
    ("Dr. Hany",   "Compilers",  12, 14),
    ("Dr. Nada",   "Security",   13, 15),
    ("Dr. Omar",   "OS",         11, 14),
    ("Dr. Laila",  "Math",       14, 16),
]


def select_bookings(requests):
    """Return the maximum number of non-overlapping bookings."""
    # 1) sort by finish time  (this IS the greedy choice)
    ordered = sorted(requests, key=lambda r: r[3])

    booked = []
    last_finish = float("-inf")
    for doctor, subject, start, finish in ordered:
        # 2) take it only if it starts after the last booked one ended
        if start >= last_finish:
            booked.append((doctor, subject, start, finish))
            last_finish = finish
    return booked


def main():
    print("=== Task 1: Smart Hall Booking (Activity Selection) ===\n")
    print("All requests:")
    for d, s, st, fn in REQUESTS:
        print(f"  {d:<10} {s:<11} {st:02d}:00 -> {fn:02d}:00")

    booked = select_bookings(REQUESTS)

    print(f"\nAccepted bookings ({len(booked)}):")
    for d, s, st, fn in booked:
        print(f"  [OK] {d:<10} {s:<11} {st:02d}:00 -> {fn:02d}:00")

    # self-check: no two accepted bookings overlap
    for a, b in zip(booked, booked[1:]):
        assert a[3] <= b[2], "overlap found!"
    assert len(booked) == 4
    print("\nSelf-check passed: no overlaps, 4 lectures booked.")


if __name__ == "__main__":
    main()
