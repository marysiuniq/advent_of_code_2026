# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 08:50:40 2026

@author: Marysia

Puzzle 8 from https://adventofcode.com/2026/day/8
"""

import math

def solve_part_one(in_seed, in_start, in_length):
    long_string = in_seed
    position = 1
    while len(long_string) < in_start + in_length:
        long_string = long_string + long_string[position-1:2*position-1][::-1]
        position += 1
    return long_string[in_start-1:in_start-1+in_length]

def solve_part_two(seed_len, in_start, in_length):
    password = ''
    for i in range(1,in_length+1):
        position_of_last_letter = in_start + 10**14 + in_length-i
        same_pos_before = find_same_pos_before(position_of_last_letter, seed_len)
        while same_pos_before >= seed_len:
            same_pos_before = find_same_pos_before(same_pos_before, seed_len)
        password = seed[same_pos_before-1] + password
    return password

def find_minimum_step_number(seed_len, position):
    delta = 1-4*(2*seed_len-2*position)
    return math.ceil((-1+delta**0.5)/2)

def find_string_length(seed_len, step_num):
    return seed_len + (1+step_num)*step_num/2

def find_same_pos_before(letter_position, seed_len):
    step_num = find_minimum_step_number(seed_len, letter_position)
    step_before_string_length = find_string_length(seed_len,step_num-1)
    added_pos = letter_position - step_before_string_length
    return int(2*step_num-added_pos)

with open('sample.txt', 'r', encoding="utf-8") as file:
    DATA = file.read()

if __name__ == "__main__":
    seed = 'abcde'
    start = 60
    length = 8
    print(solve_part_one(seed, start, length))
    print(solve_part_two(len(seed), start, length))
