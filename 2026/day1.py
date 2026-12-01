from collections import Counter
import heapq
import math


def solve(nums, k):
    counts = Counter(nums)

    # alt
    # ordered = sorted(counts, key=lambda n: counts[n], reverse=True)
    # return math.prod(ordered[:k]), math.prod(ordered[-k:])

    top = heapq.nlargest(k, counts, key=lambda n: counts[n])
    bottom = heapq.nsmallest(k, counts, key=lambda n: counts[n])
    return math.prod(top), math.prod(bottom)


if __name__ == "__main__":
    with open("day1.input") as f:
        part1, part2 = solve(map(int, f.read().split()), 3)
    print(part1, part2)
