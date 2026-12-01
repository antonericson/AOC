# pylint: disable=missing-function-docstring, missing-module-docstring, unused-argument
import time

def main():
    with open("debug.txt", "r", encoding="UTF-8") as file:
        input_lines = file.readlines()
        st1 = time.time()
        solve_one(input_lines)
        et1 = time.time()
        print(f'Part one solved in: {print_time(st1, et1)}')


        st2 = time.time()
        solve_two(input_lines)
        et2 = time.time()
        print(f'Part two solved in: {print_time(st2, et2)}')

def solve_one(input_lines):
    matrix = [i.strip() for i in input_lines]
    current_beams = []
    for y in reversed(range(len(matrix))):
        for x in range(len(matrix[y])):
            current_cell = matrix[y][x]
            
            print(matrix[y][x])



    print(f'Part one: {""}')

def solve_two(input_lines):

    print(f'Part two: {""}')

def print_time(st, et):
    res = et - st
    if res < 1:
        return f'{res * 1000} milliseconds'
    return f'{res} seconds'


if __name__ == "__main__":
    main()

