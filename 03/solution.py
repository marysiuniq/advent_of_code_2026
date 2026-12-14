# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 08:58:10 2026

@author: Marysia

Puzzle 3 from https://adventofcode.com/2026/day/3
"""

def solve_part_one(in_string):
    tree_list = parse_input(in_string)
    count_squares = 0
    for row_num, row_val in enumerate(tree_list):
        for col_num, col_val in enumerate(row_val):
            if col_val=='#':
                count_squares += find_trees([_[col_num:] for _ in tree_list[row_num:]])        
    return count_squares

def solve_part_two(in_string):
    tree_list = parse_input(in_string)
    count_squares = 0
    for row_num, row_val in enumerate(tree_list):
        for col_num, col_val in enumerate(row_val):
            if col_val=='#':
                count_squares += find_trees_rotated(tree_list, row_num, col_num)          
    return count_squares

def find_trees_rotated(in_list, row_num, col_num):
    delta_row = list(range(1,len(in_list)))
    delta_column = list(range(1,len(in_list[0])))
    count_squares = 0
    for d_row in delta_row:
        for d_col in delta_column:
            coords_row = [row_num - d_row, row_num + d_col - d_row, row_num + d_col]
            coords_col = [col_num + d_col, col_num + d_col + d_row, col_num + d_row]
            if any(_ < 0 for _ in coords_row) or any(_ > len(in_list)-1 for _ in coords_row):
                continue
            if any(_ < 0 for _ in coords_col) or any(_ >len(in_list[0])-1 for _ in coords_col):
                continue
            if (in_list[coords_row[0]][coords_col[0]]=='#' and
            in_list[coords_row[1]][coords_col[1]]=='#' and
            in_list[coords_row[2]][coords_col[2]]=='#'):
                count_squares += 1
    return count_squares

def find_trees(in_list):
    count_squares = 0
    for col_num, col_val in enumerate(in_list[0]):
        if col_num >= len(in_list):
            return count_squares
        if col_num != 0 and col_val=='#':
            if in_list[col_num][0]=='#' and in_list[col_num][col_num]=='#':
                count_squares += 1
    return count_squares

def parse_input(in_string):
    check = in_string.splitlines()
    return [list(_) for _ in check]

with open('sample.txt', 'r', encoding="utf-8") as file:
    DATA = file.read()

if __name__ == "__main__":
    SQUARES_NOT_ROTATED = solve_part_one(DATA)
    print(SQUARES_NOT_ROTATED)
    print(solve_part_two(DATA)+SQUARES_NOT_ROTATED)
    