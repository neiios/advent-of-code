from collections import Counter


def solve1(lines):
    acc = 0
    for line in lines:
        acc += chunk_and_check(line)
    return acc


def solve2(line):
    return chunk_and_check(line)


def chunk_and_check(line):
    for chunk_length in range(1, len(line)+1):
        chunks = [list(line[i:i+chunk_length]) for i in range(0, len(line), chunk_length)]
        if is_uniform(chunks, chunk_length):
            return chunk_length

def is_uniform(chunks, chunk_length):
    is_uniform = True

    for i in range(chunk_length):
        chunk_col = [chunk[i] for chunk in chunks if i < len(chunk)]
        counts = Counter(chunk_col)
        if '?' in counts:
            del counts['?']

        if len(counts) > 1:
            is_uniform = False

    return is_uniform


if __name__ == "__main__":
    f = open("day4.input").read()
    lines = f.splitlines()
    one_chonker_line = f.replace("\n", "")

    print(solve1(lines))
    print(solve2(one_chonker_line))



