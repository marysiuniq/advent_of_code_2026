# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 08:53:40 2026

@author: Marysia

Puzzle 2 from https://adventofcode.com/2026/day/2
"""

import collections

def solve_part_one(in_waypoints, in_program):
    waypoints_dict = colors_positions(in_waypoints)
    distance = 0
    position = 0
    distance_travelled = 0
    for color in in_program:
        position, distance = make_move(waypoints_dict[color], position, len(in_waypoints))
        distance_travelled += distance
    return distance_travelled

def solve_part_two(in_waypoints, in_program):
    waypoints_dict = colors_positions(in_waypoints)
    program_dict = collections.Counter(in_program)
    position = 0
    distance_travelled = 0
    while set(program_dict.values()) != {0}:
        position, color, distance = find_the_best_move(program_dict,position,waypoints_dict,len(in_waypoints))
        distance_travelled += distance
        program_dict[color] -= 1
    return distance_travelled

def colors_positions(in_waypoints):
    waypoints_dict = {'r': [], 'o': [], 'y': [], 'g': [], 'b': [], 'v': []}
    for pos, letter in enumerate(in_waypoints):
        waypoints_dict[letter] += [pos]
    return waypoints_dict

def find_the_best_move(program_dict,position,waypoints_dict, waypoints_len):
    distance = 0
    for color in program_dict:
        if program_dict[color] == 0:
            continue
        position_new, distance_new = make_move(waypoints_dict[color], position, waypoints_len)
        if distance_new > distance:
            distance = distance_new
            best_color = color
            position_best = position_new
    return position_best, best_color, distance

def make_move(color_positions, position, waypoints_len):
    distances = ([(x - position) for x in color_positions])
    distance = next(filter(lambda _: _ > 0, distances), None)
    if distance is None:
        distance = color_positions[0] + waypoints_len - position
        position = color_positions[0]
    else:
        position += distance
    return position, distance


if __name__ == "__main__":
    with open('sample.txt', 'r', encoding="utf-8") as file:
        program = file.read()
    waypoints = 'roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv'
    print(solve_part_one(waypoints, program))
    print(solve_part_two(waypoints, program))
