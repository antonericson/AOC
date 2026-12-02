# pylint: disable=missing-function-docstring, missing-module-docstring, unused-argument
import time

def main():
    with open("input.txt", "r", encoding="UTF-8") as file:
        input_lines = file.readlines()
        st1 = time.time()
        print(f'Part one: {solve_one(input_lines)}')
        et1 = time.time()
        print(f'Part one solved in: {print_time(st1, et1)}')


        st2 = time.time()
        print(f'Part two: {solve_two(input_lines)}')
        et2 = time.time()
        print(f'Part two solved in: {print_time(st2, et2)}')

def solve_one(input_lines):
    instructions = list(input_lines[0])
    pattern = ["r","o","y","g","b","v"]
    robot_pos_index = 0
    robot_travel = 0
    for instruction in instructions:
        next_index = pattern.index(instruction)
        if next_index <= robot_pos_index:
            robot_travel += len(pattern) - robot_pos_index + next_index
        else:
            robot_travel += next_index - robot_pos_index
        robot_pos_index = next_index
    return robot_travel

def solve_two(input_lines):
    instructions = list(input_lines[0])
    pattern = ["r","o","y","g","b","v"]
    robot_pos_index = 0
    possible_moves = {i:instructions.count(i) for i in instructions}
    final_instructions = ""
    for _ in range(0, len(instructions)):
        current_optimal_index = robot_pos_index
        while True:
            if possible_moves.get(pattern[current_optimal_index], 0) >= 1:
                possible_moves[pattern[current_optimal_index]] -= 1
                final_instructions += pattern[current_optimal_index]
                break
            else:
                current_optimal_index = (current_optimal_index % len(pattern)) - 1
                
                
    return solve_one([final_instructions])

def print_time(st, et):
    res = et - st
    if res < 1:
        return f'{res * 1000} milliseconds'
    return f'{res} seconds'


if __name__ == "__main__":
    main()

