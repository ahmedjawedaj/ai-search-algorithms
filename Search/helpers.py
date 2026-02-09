
OFFSETS = {'N': (-1, 0), 'E': (0, 1), 'S': (1, 0), 'W': (0, -1)}
ORDER = ['N', 'E', 'S', 'W']


def neighbors(m, cell):
    x, y = cell
    for d in ORDER:
        if m.maze_map[(x, y)][d] == 1:
            dx, dy = OFFSETS[d]
            yield x + dx, y + dy

