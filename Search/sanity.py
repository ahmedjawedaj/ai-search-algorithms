import os
from maze_visual import maze, agent, COLOR
from helpers import neighbors

def DFS(maze, start, goal):
    '''
    This function should implement the Depth First Search algorithm.
    The inputs to this function are:
        maze: The maze object
        start: The start position of the agent as a tuple (x,y)
        goal: The goal position of the agent as a tuple (x,y)
    The function should return:
        a list containing all the positions visited by the search algorithm
        a list containing the positions in the final path from the start to the goal
    '''

    visited_positions = []
    path_to_goal = []

    # Depth-First Search (DFS) implementation
    # NOTE: Think about what direction you should explore first in the event of multiple options.
    #       The start position is bottom right and the goal is top left.


    stack = [start]  # frontier
    visited = set()
    predecessors = {start: None}

    while stack:
        current = stack.pop()  # expand here
        if current in visited:
            continue
        visited.add(current)
        visited_positions.append(current)

        if current == goal:
            # backtrack using predecessors
            path = []
            node = goal
            while node is not None:
                path.append(node)
                node = predecessors[node]
            path_to_goal = list(reversed(path))
            return visited_positions, path_to_goal

        # explore neighbors in a fixed NESW order
        for nbr in neighbors(m, current):
            if nbr not in visited and nbr not in predecessors:
                predecessors[nbr] = current
                stack.append(nbr)

    return visited_positions, path_to_goal


def build_maze():
    m = maze(20, 20)  # ONE instance
    csv_path = os.path.join(os.path.dirname(__file__), "maze_config.csv")
    print("CSV exists?", os.path.isfile(csv_path), "->", csv_path)
    m.LoadMaze(x=1, y=1, loadMaze=csv_path, theme="dark")
    return m


if __name__ == "__main__":
    m = build_maze()
    start = (m.rows, m.cols)
    goal  = (1, 1)

    explored, path_to_goal = DFS(m, start, goal)
    print("agents before:", len(m._agents))
    a = agent(m, *start, filled=True, color=COLOR.blue)
    b = agent(m, *start, filled=True, color=COLOR.red)
    print("agents after:", len(m._agents))

    print("explored len:", len(explored), "path len:", len(path_to_goal))
    m.tracePath({a: explored.copy()},    delay=15)
    m.tracePath({b: path_to_goal.copy()}, delay=40)

    m.run()
