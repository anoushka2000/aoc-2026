import numpy as np


def parse_grid(grid: str):
    return [list(row.strip()) for row in grid.strip().split("\n")]


def check_square(row, col, grid):
    count = 0
    grid_size = grid.shape[0]
    for end_row in range(row + 1, grid_size):
        if grid[end_row][col] != "#":
            continue
        else:
            side_len = end_row - row
            if col + side_len >= grid_size:
                continue
            elif (
                grid[row][col + side_len] == "#"
                and grid[end_row][col + side_len] == "#"
            ):
                count += 1
    return count


def count_squares(grid):
    count = 0
    grid = np.array(parse_grid(grid))
    grid_size = grid.shape[0]
    for row in range(grid_size):
        for col in range(grid_size):
            if grid[row][col] != "#":
                continue
            else:
                count += check_square(row, col, grid)
    return count


def check_rotated_square(row, col, grid):
    count = 0
    grid_size = grid.shape[0]
    for end_row in range(row + 1, grid_size):
        for end_col in range(col, grid_size):
            dr = end_row - row
            dc = end_col - col
            coords = [
                (row + dr, col + dc),
                (row - dc, col + dr),
                (row + dr - dc, col + dc + dr),
            ]
            if any(
                [
                    r < 0 or r >= grid_size or c < 0 or c >= grid_size
                    for (r, c) in coords
                ]
            ):
                continue
            elif all([grid[r][c] == "#" for (r, c) in coords]):
                count += 1
    return count


def count_rotated_squares(grid):
    count = 0
    grid = np.array(parse_grid(grid))
    grid_size = grid.shape[0]
    for row in range(grid_size):
        for col in range(grid_size):
            if grid[row][col] != "#":
                continue
            else:
                count += check_rotated_square(row, col, grid)
    return count


if __name__ == "__main__":
    # grid = """
    #         #####
    #         #####
    #         #####
    #         #####
    #         #####
    #         """
    # grid = """
    #         #.#.#
    #         .....
    #         #.#.#
    #         .....
    #         #.#.#
    #         """
    # grid = """
    #         #...#..
    #         .......
    #         ..#...#
    #         .......
    #         #...#..
    #         .......
    #         ..#...#
    #        """
    grid = """
            #######
            #######
            #######
            #######
            #######
            #######
            #######
            """
    # print(count_rotated_squares(grid))
    with open("input.txt", "r", encoding="utf-8") as file:
        grid = file.read()
        print(count_rotated_squares(grid))
