# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 08:53:27 2026

@author: Marysia

Puzzle 4 from https://adventofcode.com/2026/day/4
"""

def solve_part_one(in_string):
    barcodes_list = parse_input(in_string)
    total_instructions_number = 0
    for barcode in barcodes_list:
        num_of_different_chars = len(set(barcode))
        instructions_len = find_the_shortest_instruction(barcode,
                                                         max(num_of_different_chars-1,1))
        total_instructions_number += instructions_len
    return total_instructions_number

def solve_part_two(in_string):
    barcode = ''.join(parse_input(in_string))
    num_of_different_chars = len(set(barcode))
    return find_the_shortest_instruction(barcode, 
                                         max(num_of_different_chars-1,1)) 

def find_the_shortest_instruction(in_string, instructions_len):
    while (not(len(set(in_string[::instructions_len]))== 1 or
               (len(set(in_string[::instructions_len]))== 2 and
                '?' in set(in_string[::instructions_len])) )):
        instructions_len += 1
    if not check_others(in_string, instructions_len):
        instructions_len = find_the_shortest_instruction(in_string,
                                                         instructions_len + 1)
    return instructions_len

def check_others(in_string, instructions_len):
    start_pos = 1
    while start_pos < instructions_len:
        if (len(set(in_string[start_pos::instructions_len]))== 1 or
            (len(set(in_string[start_pos::instructions_len]))== 2 and
             '?' in set(in_string[start_pos::instructions_len]))):
            start_pos += 1
        else:
            return 0
    return 1


def parse_input(in_string):
    return in_string.splitlines()

with open('input.txt', 'r', encoding="utf-8") as file:
    DATA = file.read()

if __name__ == "__main__":
    print(solve_part_one(DATA))
    print(solve_part_two(DATA))
    