from typing import List


def read_whole_file_by_line(path: str) -> List[str]:
    output = []
    with open(path) as file:
        for line in file:
            output.append(line)
    file.close()
    return output


def convert_line_to_int(line: str, sep: str) -> List[int]:
    return list(map(int, line.strip().split(sep)))


def get_neighbors_grid_3_by_3(x, y, grid):
    neighbors = []
    directions = [(-1, -1), (-1, 1), (1, -1), (1, 1), (-1, 0), (1, 0), (0, -1), (0, 1)]
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
            neighbors.append((nx, ny))
    return neighbors


def get_neighbors_grid_no_diagonal(x, y, grid):
    neighbors = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
            neighbors.append((nx, ny))
    return neighbors
