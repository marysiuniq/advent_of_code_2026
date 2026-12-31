# -*- coding: utf-8 -*-
"""
@author: Marysia

Puzzle 6 from https://adventofcode.com/2026/day/6
"""
import networkx as nx

def solve_part_one(graph):
    return nx.center(graph)

def solve_part_two(graph,coord_1,coord_2,coord_3, target_key):
    middle_node = nx.center(graph)[0]
    corners = [node for node, degree in graph.degree() if degree == 2]
    distances_to_corners = [len(nx.shortest_path(graph, source=corners[0],
                            target=corners[_])) for _ in range(1,4)]
    index_max = max(range(len(distances_to_corners)), key=distances_to_corners.__getitem__)
    corners_tmp = [node for node, degree in graph.degree() if degree == 2]
    side_len = min(distances_to_corners)-1
    mesh_coordinates = {}
    mesh_coordinates[corners_tmp.pop(0)] = (0,0)
    mesh_coordinates[corners_tmp.pop(index_max)] = (side_len,side_len)
    side_left = nx.shortest_path(graph, source=corners[0], target=corners_tmp[1])
    side_right = nx.shortest_path(graph, source=corners_tmp[0], target=corners[index_max+1])
    mesh_coordinates = nodes_to_coordinates(graph,side_left, side_right)
    mesh_coordinates = adjust_grid(mesh_coordinates, coord_1, mesh_coordinates['1'])
    iterator = 0
    while mesh_coordinates['2'] != coord_2 or mesh_coordinates['3'] != coord_3:
        mesh_coordinates = rotate_grid_90(mesh_coordinates, coord_1)
        iterator += 1
        if iterator == 4:
            mesh_coordinates = flip_grid(mesh_coordinates, mesh_coordinates[middle_node])
            mesh_coordinates = adjust_grid(mesh_coordinates, coord_1, mesh_coordinates['1'])
            break
    while mesh_coordinates['2'] != coord_2 or mesh_coordinates['3'] != coord_3:
        mesh_coordinates = rotate_grid_90(mesh_coordinates, coord_1)
    return mesh_coordinates[target_key]

def adjust_grid(mesh_coordinates,coord_ref, coord_cur):
    delta_x = coord_ref[0]-coord_cur[0]
    delta_y = coord_ref[1]-coord_cur[1]
    return shift_grid(mesh_coordinates, delta_x, delta_y)

def shift_grid(grid_dict, x_shift, y_shift):
    for node in grid_dict:
        grid_dict[node] = (grid_dict[node][0]+x_shift,grid_dict[node][1]+y_shift)
    return grid_dict

def flip_grid(grid_dict, middle_coord):
    for node in grid_dict:
        grid_dict[node] = (grid_dict[node][0],-grid_dict[node][1]+2*middle_coord[1])
    return grid_dict

def rotate_grid_90(grid_dict, middle_coord):
    for node in grid_dict:
        grid_dict[node] = (-(grid_dict[node][1] - middle_coord[1]) +
                           middle_coord[0], grid_dict[node][0] -
                           middle_coord[0] + middle_coord[1])
    return grid_dict

def nodes_to_coordinates(graph,side_left, side_right):
    mesh_coordinates = {}
    for ind, _ in enumerate(side_left):
        layer = nx.shortest_path(graph, source=side_left[ind], target=side_right[ind])
        for ind_layer, node_layer in enumerate(layer):
            mesh_coordinates[node_layer] = (ind_layer,ind)
    return mesh_coordinates

def _create_lists(in_list):
    left_list = [int(_[0]) for _ in in_list]
    right_list = [int(_[1]) for _ in in_list]
    return left_list, right_list

def input_to_nodes(in_string):
    instructions = in_string.splitlines()
    edges_list = []
    for entry in instructions:
        nodes = entry.split('-')
        node_one = nodes[0]
        nodes_connected = nodes[1].split(',')
        while nodes_connected:
            connected_node = nodes_connected.pop(0)
            edges_list.append((node_one,connected_node))
    return edges_list

def parse_input(in_string):
    check = in_string.splitlines()
    return _create_lists([_.split() for _ in check])

with open('sample.txt', 'r', encoding="utf-8") as file:
    DATA = file.read()

if __name__ == "__main__":
    G = nx.Graph()
    G.add_edges_from(input_to_nodes(DATA))
    print(solve_part_one(G))
    COORD_1 = (11,20)
    COORD_2 = (10,22)
    COORD_3 = (12,20)
    # COORD_1 = (47,30)
    # COORD_2 = (29,59)
    # COORD_3 = (56,35)
    print(solve_part_two(G,COORD_1,COORD_2,COORD_3,'7'))
    
