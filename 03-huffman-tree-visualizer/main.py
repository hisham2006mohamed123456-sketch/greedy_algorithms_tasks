"""
Task 3 - Huffman Tree Visualizer       (Lecture slide 49)
Algorithm : Huffman coding (greedy)
Greedy rule: repeatedly merge the TWO least frequent nodes into one.
             Frequent characters end up near the root = short codes.

Input : any text (pass it as an argument, or use the default)
Output: frequency table, ASCII tree, code table, encoded bits, saving %
Cost  : O(n log n) with a min-heap
Usage : python main.py "your text here"
"""
import heapq
import sys
from itertools import count


class Node:
    def __init__(self, freq, char=None, left=None, right=None):
        self.freq, self.char, self.left, self.right = freq, char, left, right


def build_tree(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1

    tie = count()  # tie-breaker so the heap never compares Node objects
    heap = [(f, next(tie), Node(f, c)) for c, f in freq.items()]
    heapq.heapify(heap)

    if len(heap) == 1:  # text with one distinct character
        f, _, only = heap[0]
        return freq, Node(f, left=only)

    while len(heap) > 1:
        f1, _, a = heapq.heappop(heap)   # least frequent
        f2, _, b = heapq.heappop(heap)   # second least frequent
        heapq.heappush(heap, (f1 + f2, next(tie), Node(f1 + f2, left=a, right=b)))
    return freq, heap[0][2]


def build_codes(node, prefix="", table=None):
    table = {} if table is None else table
    if node.char is not None:
        table[node.char] = prefix or "0"
    else:
        build_codes(node.left, prefix + "0", table)
        build_codes(node.right, prefix + "1", table)
    return table


def show(ch):
    return {" ": "' '", "\n": "\\n"}.get(ch, ch)


def draw_tree(node, prefix="", edge=""):
    """Print the tree sideways: left branch = 0, right branch = 1."""
    label = f"{show(node.char)}:{node.freq}" if node.char is not None else f"*:{node.freq}"
    print(f"{prefix}{edge}{label}")
    kids = [(k, b) for k, b in ((node.left, "0"), (node.right, "1")) if k]
    for i, (kid, bit) in enumerate(kids):
        last = i == len(kids) - 1
        draw_tree(kid, prefix + ("    " if edge == "" else ("    " if edge.startswith("`") else "|   ")),
                  ("`-" if last else "|-") + f"[{bit}]-")


def main():
    text = " ".join(sys.argv[1:]) or "abracadabra alakazam"
    print("=== Task 3: Huffman Tree Visualizer ===\n")
    print(f"Text: {text!r}\n")

    freq, root = build_tree(text)
    codes = build_codes(root)

    print("Tree (left = 0, right = 1, * = internal node):")
    draw_tree(root)

    print(f"\n{'Char':<6}{'Freq':>5}  Code")
    for ch in sorted(codes, key=lambda c: (len(codes[c]), codes[c])):
        print(f"{show(ch):<6}{freq[ch]:>5}  {codes[ch]}")

    encoded = "".join(codes[c] for c in text)
    original_bits = len(text) * 8
    saved = 100 * (1 - len(encoded) / original_bits)
    print(f"\nEncoded : {encoded}")
    print(f"Original: {original_bits} bits (8 per char)")
    print(f"Huffman : {len(encoded)} bits")
    print(f"Saved   : {saved:.1f}%")

    # self-check: decoding gives the original text back
    rev = {v: k for k, v in codes.items()}
    out, cur = [], ""
    for bit in encoded:
        cur += bit
        if cur in rev:
            out.append(rev[cur])
            cur = ""
    assert "".join(out) == text
    print("\nSelf-check passed: decoded text equals the original.")


if __name__ == "__main__":
    main()
