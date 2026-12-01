# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 11:49:34 2026

@author: Marysia

Puzzle 1 from https://adventofcode.com/2026/day/1
"""

def solve_part_one(in_string):
    return multiply_ids(in_string, 'max')

def solve_part_two(in_string):
    return multiply_ids(in_string, 'min')

def multiply_ids(in_string, minmax):
    id_list = parse_input(in_string)
    counter = 3
    most_common_multiplied = 1
    while counter > 0:
        most_common_value = most_or_least_common(id_list, minmax)
        id_list = [_ for _ in id_list if _ != most_common_value]
        most_common_multiplied *= int(most_common_value)
        counter -= 1
    return most_common_multiplied

def most_or_least_common(lst, minmax):
    if minmax == 'max':
        return max(set(lst), key=lst.count)
    if minmax == 'min':
        return min(set(lst), key=lst.count)
    else:
        raise TypeError("Invalid argument. Should be either 'max' or 'min'.") 

def parse_input(in_string):
    return in_string.splitlines()

with open('sample.txt', 'r', encoding="utf-8") as file:
    DATA = file.read()

if __name__ == "__main__":
    print(solve_part_one(DATA))
    print(solve_part_two(DATA))
