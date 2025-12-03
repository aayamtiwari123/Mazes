import random

HEIGHT = 15
WIDTH  = 15

def init_maze(H, W):
    return [['#' for _ in range(W)] for _ in range(H)]

def neighbour(x, y, maze):
    moves = [(-2,0), (2,0), (0,-2), (0,2)]
    record = []
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 < nx < len(maze[0]) - 1 and 0 < ny < len(maze) - 1:
            if maze[ny][nx] == '#':
                record.append((nx, ny))
    return record

def prim(H, W):
    maze = init_maze(H, W)

    # pick random odd cell
    x = random.randrange(1, W, 2)
    y = random.randrange(1, H, 2)
    maze[y][x] = ' '

    wall = [(x, y)]

    while wall:
        # Pick a random frontier cell
        x, y = random.choice(wall)
        nb = neighbour(x, y, maze)

        if nb:
            nx, ny = random.choice(nb)
            maze[ny][nx] = ' '
            maze[y + (ny - y)//2][x + (nx - x)//2] = ' '
            wall.append((nx, ny))
        else:
            wall.remove((x, y))

    maze[0][1] = 'S'
    maze[H - 1][W - 2] = 'E'
    return maze

def print_maze(maze):
    for row in maze:
        print(''.join(row))

maze = prim(HEIGHT, WIDTH)
print_maze(maze)
