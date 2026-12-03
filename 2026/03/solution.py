# pylint: disable=missing-function-docstring, missing-module-docstring, unused-argument
import time

def main():
    with open("input.txt", "r", encoding="UTF-8") as file:
        input_lines = [list(row.strip()) for row in file.readlines()]
        st1 = time.time()
        solve_one(input_lines)
        et1 = time.time()
        print(f'Part one solved in: {print_time(st1, et1)}')


        st2 = time.time()
        solve_two(input_lines)
        et2 = time.time()
        print(f'Part two solved in: {print_time(st2, et2)}')

def solve_one(input_lines: list[list[str]]):
    matrix = input_lines
    matrix_size = len(matrix)
    squares = 0
    for y in range(matrix_size-1):
        for x in range(matrix_size-1):
            if matrix[y][x] == "#":
                current_y = y+1
                while current_y < matrix_size:
                    if matrix[current_y][x] == "#":
                        y_diff = current_y - y
                        if x+y_diff < matrix_size:
                            if matrix[y][x+y_diff] == "#" and matrix[current_y][x+y_diff] == "#":
                                squares += 1
                    current_y += 1

    print(f'Part one: {squares}')

def solve_two(input_lines):
    matrix = input_lines
    matrix_size = len(matrix)
    squares = 0
    for y in range(matrix_size-1):
        for x in range(matrix_size-1):
            if matrix[y][x] == "#":
                current_y = y+1
                while current_y < matrix_size:
                    current_x = x
                    if matrix[current_y][x] == "#":
                        y_diff = current_y - y
                        if x+y_diff < matrix_size:
                            if matrix[y][x+y_diff] == "#" and matrix[current_y][x+y_diff] == "#":
                                squares += 1
                    current_x -= 1
                    while current_x >= 0:
                        if matrix[current_y][current_x] == "#":
                            x_diff =  x - current_x
                            y_diff = current_y - y
                            if x + y_diff < matrix_size and current_y + x_diff < matrix_size:
                                if matrix[y+x_diff][x+y_diff] == "#" and matrix[current_y+x_diff][current_x+y_diff] == "#":
                                    squares += 1
                        current_x -= 1
                            
                    current_y += 1
    print(f'Part two: {squares}')

def print_time(st, et):
    res = et - st
    if res < 1:
        return f'{res * 1000} milliseconds'
    return f'{res} seconds'


if __name__ == "__main__":
    main()

