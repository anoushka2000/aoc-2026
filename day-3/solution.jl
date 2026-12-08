function parse_grid(grid:: String)
    return collect.(split(strip(grid), '\n'))
end

function check_square(row:: Int, col:: Int, grid:: Vector{Vector{Char}})
    count = 0
    grid_size = length(grid[1]) 
    for end_row in (row + 1): grid_size
        if grid[end_row][col] != '#'
            continue
        else
            side_len = end_row - row
            if col + side_len > grid_size
                continue
            elseif (
                (grid[row][col + side_len] == '#')
                && (grid[end_row][col + side_len] == '#')
            )
                count += 1
            end
        end
    end
    return count
end

function count_squares(grid:: String)
    count = 0
    grid = parse_grid(grid)
    grid_size = length(grid[1]) 
    for row in 1:grid_size
        for col in 1:grid_size
            if grid[row][col] != '#'
                continue
            else
                count += check_square(row, col, grid)
            end
        end
    end
    return count
end

function count_rotated_squares(grid:: String)
    count = 0
    grid = parse_grid(grid)
    grid_size = length(grid[1]) 
    for row in 1:grid_size
        for col in 1:grid_size
            if grid[row][col] != '#'
                continue
            else
                count += check_rotated_square(row, col, grid)
            end
        end
    end
    return count
end

function check_rotated_square(row:: Int, col:: Int, grid:: Vector{Vector{Char}})
    count = 0
    grid_size = length(grid[1]) 
    for end_row in (row + 1) : grid_size
        for end_col in col: grid_size
            dr = end_row - row
            dc = end_col - col
            coords = [
                (row + dr, col + dc),
                (row - dc, col + dr),
                (row + dr - dc, col + dc + dr),
            ]
            if any(
                [
                    r < 1 || r > grid_size || c < 1 || c > grid_size
                    for (r, c) in coords
                ]
            )
                continue
            elseif all([grid[r][c] == '#' for (r, c) in coords])
                count += 1
            end
        end
    end
    return count
end

grid = """
        #######
        #######
        #######
        #######
        #######
        #######
        #######
        """
@info count_rotated_squares(grid)