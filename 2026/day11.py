import math
import re
from pathlib import Path

def parse(file):
    instructions = []
    for line in file.splitlines():
        instruction = []
        parts = line.split(" if ")
        instruction += re.findall(r"(\S+) (\+|\-) (\S+)", parts[0])
        if len(parts) == 2:
            instruction += re.findall(r"(\S+) (\<|\>) (\S+)", parts[1])
        instructions.append(instruction)
    return instructions

def should_execute(acc, condition):
    match condition:
        case [(_, ">", operand)]:
            return acc > int(operand)
        case [(_, "<", operand)]:
            return acc < int(operand)
        case _:
            return True

def execute(instructions, init_acc):
    acc = init_acc
    for i in instructions:
        match i:
            case [("acc", "+", operand), *condition]: 
                acc += int(operand) if should_execute(acc, condition) else 0
            case [(operand, "-", "acc"), *condition]:
                acc = int(operand) - acc if should_execute(acc, condition) else acc
    return acc



def antiexecute(instructions, target):
    intervals = [[target, target]]

    def intersect(a, b):
        s, e = max(a[0], b[0]), min(a[1], b[1])
        return [s, e] if s <= e else None

    def merge_all(intervals):
        intervals.sort()
        merged = [intervals[0]]
        for s, e in intervals[1:]:
            if s <= merged[-1][1] + 1:
                merged[-1][1] = max(merged[-1][1], e)
            else:
                merged.append([s, e])
        return merged

    def apply_condition(executed, skipped, condition):
        match condition:
            case [(_, ">", operand)]:
                return intersect(executed, [int(operand)y + 1, math.inf]), intersect(skipped, [-math.inf, int(operand)])
            case [(_, "<", operand)]:
                return intersect(executed, [-math.inf, int(operand) - 1]), intersect(skipped, [int(operand), math.inf])
            case _:
                return executed, None

    for instruction in reversed(instructions):
        next_intervals = []
        for acc_cur_lo, acc_cur_hi in intervals:
            match instruction:
                case [("acc", "+", operand), *condition]:
                    executed = [acc_cur_lo - int(operand), acc_cur_hi - int(operand)]
                case [(operand, "-", "acc"), *condition]:
                    executed = [int(operand) - acc_cur_hi, int(operand) - acc_cur_lo]
            for branch in apply_condition(executed, [acc_cur_lo, acc_cur_hi], condition):
                if branch is not None:
                    next_intervals.append(branch)
        intervals = merge_all(next_intervals)

    return sum(hi - lo + 1 for lo, hi in intervals)


if __name__ == "__main__":
    example = parse(Path("day11.example.input").read_text())
    real = parse(Path("day11.input").read_text())
    print(execute(example, 2026))
    print(execute(real, 2026))
    print(antiexecute(example, 2026))
    print(antiexecute(real, 2026))
