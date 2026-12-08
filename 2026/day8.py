import re
import math


def solve1(seed, s, l) -> str:
    def do_step(word, n) -> str:
        if len(word) > s + l:
            return word
        ni = n - 1
        return do_step(word + word[ni:ni + n][::-1], n + 1)

    pass_word = do_step(seed, 1)
    return pass_word[s - 1:s - 1 + l]


def solve2(seed, s, l) -> str:
    seed_len = len(seed)

    def char_at(p) -> str:
        while p > seed_len:
            k = p - seed_len
            n = (math.isqrt(8 * k - 7) + 1) // 2
            p = n + n * (n + 1) // 2 - k
        return seed[p - 1]

    return "".join(char_at(p) for p in range(s, s + l))


if __name__ == "__main__":
    seed, s, l = "abcde", 60, 8
    print(solve1(seed, s, l))

    seed, s, l = "qkbfmvhp", 1453, 16
    print(solve1(seed, s, l))

    seed, s, l = "abcde", 100000000000060, 8
    print(solve2(seed, s, l))

    seed, s, l = "qkbfmvhp", 100000000000000 + 1453, 16
    print(solve2(seed, s, l))
