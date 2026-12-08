# pylint: disable=missing-function-docstring, missing-module-docstring, unused-argument
import time
from itertools import product

def main():
    with open("input.txt", "r", encoding="UTF-8") as file:
        input_lines = file.readlines()
        st1 = time.time()
        solve_one(input_lines)
        et1 = time.time()
        print(f'Part one solved in: {print_time(st1, et1)}')


        st2 = time.time()
        solve_two(input_lines)
        et2 = time.time()
        print(f'Part two solved in: {print_time(st2, et2)}')

def press(current_result, instruction):
    if instruction == "oct":
        new_value = str(format(int(current_result), 'o'))
    elif instruction == "bksp":
        if len(current_result) > 1:
            new_value = current_result[:-1]
        else:
            new_value = "0"
    elif "*" in instruction:
        new_value = str(int(current_result) * int(instruction.split("*")[1]))
    elif "/" in instruction:
        new_value = str(int(current_result) // int(instruction.split("/")[1]))
    elif "->" in instruction:
        from_to = instruction.split("->")
        new_value = str(int(current_result.replace(from_to[0], from_to[1])))
    else:
        if current_result == "0":
            new_value = instruction
        else:
            new_value = current_result + instruction

    if len(new_value) <= 4:
        return new_value
    return current_result

def solve_one(input_lines):
    instructions: list[str] = input_lines[0].strip().replace("[","").replace("]","").split(" ")
    results = set()
    for instruction_combination in product(instructions, repeat=3):
        current_result = "0"
        for instruction in instruction_combination:
            current_result = press(current_result, instruction)
        results.add(int(current_result))

    print(f'Part one: {sum(results)}')


def solve_two(input_lines):
    instructions: list[str] = input_lines[0].strip().replace("[", "").replace("]", "").split(" ")
    results = {"0"}
    while True:
        new_results = set()
        for value in results:
            for instruction in instructions:
                new_results.add(press(value, instruction))
        if new_results <= results:
            break
        results |= new_results
    print(f'Part two: {sum(int(v) for v in results)}')


def print_time(st, et):
    res = et - st
    if res < 1:
        return f'{res * 1000} milliseconds'
    return f'{res} seconds'


if __name__ == "__main__":
    main()

