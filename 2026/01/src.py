import sys
from collections import Counter
from math import prod


if __name__ == "__main__":
    counts = Counter(int(line) for line in sys.stdin.read().split())
    sorted_counts = [i for i, _ in counts.most_common()]

    print(f"Part a: {prod(sorted_counts[:3])}")
    print(f"Part b: {prod(sorted_counts[-3:])}")
