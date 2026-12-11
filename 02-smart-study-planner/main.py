"""
Task 2 - Smart Study Planner           (Lecture slide 34)
Algorithm : Fractional Knapsack (greedy)
Greedy rule: study first the topic with the highest  marks / hour.
             The last topic may be studied only partly (fractional).

Input : topics (hours needed, marks you gain), total hours available
Output: hours to spend on each topic
Cost  : O(n log n)
"""

# (topic, hours_needed, marks_gained_if_fully_studied)
TOPICS = [
    ("Greedy Algorithms",   4, 20),
    ("Dynamic Programming", 6, 24),
    ("Graphs",              3, 18),
    ("Sorting",             2, 6),
    ("Complexity",          5, 10),
]
TOTAL_HOURS = 10


def plan_study(topics, total_hours):
    """Return (plan, total_marks) where plan = [(topic, hours, marks)]."""
    # 1) rank topics by value per hour, best first  (the greedy choice)
    ranked = sorted(topics, key=lambda t: t[2] / t[1], reverse=True)

    plan, remaining, total_marks = [], total_hours, 0.0
    for name, hours, marks in ranked:
        if remaining <= 0:
            break
        # 2) take the whole topic if it fits, otherwise only a fraction
        take = min(hours, remaining)
        gained = marks * (take / hours)
        plan.append((name, take, gained))
        remaining -= take
        total_marks += gained
    return plan, total_marks


def main():
    print("=== Task 2: Smart Study Planner (Fractional Knapsack) ===\n")
    print(f"Hours available: {TOTAL_HOURS}\n")
    print(f"{'Topic':<22}{'Hours':>6}{'Marks':>7}{'Marks/hr':>10}")
    for n, h, m in TOPICS:
        print(f"{n:<22}{h:>6}{m:>7}{m / h:>10.2f}")

    plan, total = plan_study(TOPICS, TOTAL_HOURS)

    print("\nStudy plan (best marks per hour first):")
    for name, hours, gained in plan:
        print(f"  {name:<22}{hours:>4} h  -> +{gained:.1f} marks")
    print(f"\nTotal marks expected: {total:.1f}")

    assert abs(sum(h for _, h, _ in plan) - TOTAL_HOURS) < 1e-9
    assert abs(total - 50.0) < 1e-9
    print("Self-check passed: 10 hours used, 50.0 marks.")


if __name__ == "__main__":
    main()
