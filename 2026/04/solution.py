# pylint: disable=missing-function-docstring, missing-module-docstring, unused-argument
import time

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

def solve_one(input_lines):
    result = 0
    for barcode_row in input_lines:
        barcode = barcode_row.strip()
        min_instructions = 1
        while min_instructions <= len(barcode):
            barcode_split_by_min_instructions = [barcode[i:i + min_instructions] for i in range(0, len(barcode), min_instructions)]
            index_lists = [""] * len(barcode)
            for barcode_part in barcode_split_by_min_instructions:
                for i, x in enumerate(barcode_part):
                    index_lists[i] += x
            does_work = True
            for index_list in index_lists:
                if len(set(index_list.replace("?",""))) > 1:
                    does_work = False
            if does_work:
                break
            min_instructions += 1
        
        result += min_instructions

    print(f'Part one: {result}')

def solve_two(input_lines):
    barcode = ""
    for line in input_lines:
        barcode += line.strip()
    min_instructions = 1
    while min_instructions <= len(barcode):
        barcode_split_by_min_instructions = [barcode[i:i + min_instructions] for i in range(0, len(barcode), min_instructions)]
        index_lists = [""] * len(barcode)
        for barcode_part in barcode_split_by_min_instructions:
            for i, x in enumerate(barcode_part):
                index_lists[i] += x
        does_work = True
        for index_list in index_lists:
            if len(set(index_list.replace("?",""))) > 1:
                does_work = False
        if does_work:
            break
        min_instructions += 1
    print(f'Part two: {min_instructions}')

def print_time(st, et):
    res = et - st
    if res < 1:
        return f'{res * 1000} milliseconds'
    return f'{res} seconds'


if __name__ == "__main__":
    main()

