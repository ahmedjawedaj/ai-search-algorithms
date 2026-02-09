# Importing modules and libraries
import os
import sys
import argparse
import time
from collections import deque
import heapq, math

# Import any other modules you want to use here
from maze_visual import maze, agent, COLOR


# DO NOT CHANGE THESE LINES OF CODE
# ----------------------------------
ROWS = 20  # Number of rows in the maze
COLS = 20  # Number of columns in the maze
OFFSETS = {'N': (-1, 0), 'E': (0, 1), 'S': (1, 0), 'W': (0, -1)}
ORDER = ['N', 'E', 'S', 'W']


# Load the maze from the csv file. You may need to change this path depending on where you save the files.


def build_maze():
    m = maze(ROWS, COLS)  # ONE instance
    csv_path = os.path.join(os.path.dirname(__file__), "maze_config.csv")
    print("CSV exists?", os.path.isfile(csv_path), "->", csv_path)
    m.LoadMaze(x=1, y=1, loadMaze=csv_path, theme="dark")
    return m


# visit neighbours (traverse)
def neighbors(m, cell):
    x, y = cell
    for d in ORDER:
        if m.maze_map[(x, y)][d] == 1:
            dx, dy = OFFSETS[d]
            yield x + dx, y + dy


# backtracking
def reconstruct_path(parent, goal):
    path = []
    c = goal
    while c is not None:
        path.append(c)
        c = parent.get(c)
    return list(reversed(path))


class Stack:

    def __init__(self):
        self.items = []

    def is_empty(self):
        return not self.items

    def push(self, item):
        self.items.append(item)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)


class Queue:
    def __init__(self):
        self.items = deque()

    def is_empty(self):
        return not self.items

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.popleft()

    def size(self):
        return len(self.items)

    def peek(self):
        return self.items[0]

    def __str__(self):
        return str(self.items)


class PriorityQueue:
    def __init__(self):
        self.elements = []

    def is_empty(self):
        return not self.elements

    def put(self, item, priority):
        heapq.heappush(self.elements, (priority, item))

    def get(self):
        return heapq.heappop(self.elements)[1]

    def __str__(self):
        return str(self.elements)


def DFS(m, start, goal):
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

    stack = Stack()
    stack.push(start)
    parent = {start: None}
    seen = set()

    while not stack.is_empty():
        c = stack.pop()
        if c in seen:
            continue
        seen.add(c)
        visited_positions.append(c)

        if c == goal:
            path_to_goal = reconstruct_path(parent, goal)
            break

        for nb in neighbors(m, c):
            if nb not in parent:
                parent[nb] = c
                stack.push(nb)

    return visited_positions, path_to_goal


def BFS(m, start, goal):
    '''
    This function should implement the Breadth First Search algorithm.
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

    # TODO: Implement Breadth-First Search (BFS) algorithm here

    q = Queue()
    q.enqueue(start)
    parent = {start: None}
    seen = {start}

    while not q.is_empty():
        c = q.dequeue()
        visited_positions.append(c)

        if c == goal:
            path_to_goal = reconstruct_path(parent, goal)
            break

        for nb in neighbors(m, c):
            if nb not in seen:
                seen.add(nb)
                parent[nb] = c
                q.enqueue(nb)

    return visited_positions, path_to_goal


def heuristic(position, goal):
    '''
    This function should implement Euclidean Distance as the heuristic function used in A* algorithm.
    The inputs to this function are:
        position: The current position of the agent as a tuple (x,y)
        goal: The goal position of the agent as a tuple (x,y)
    The function should return:
        the heuristic value of the given position
    '''

    dx = position[0] - goal[0]
    dy = position[1] - goal[1]
    h = math.hypot(dx, dy)
    return h


def AStar(m, start, goal):
    '''
    This function should implement the A* algorithm.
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

    # A* Search implementation
    # NOTE: The cost of moving one step is 1 for this maze
    #       Use Euclidean distance as the heuristic function

    g_score = {start: 0.0}
    parent = {start: None}
    priority_queue = PriorityQueue()
    priority_queue.put(start, heuristic(start, goal))
    closed = set()

    while not priority_queue.is_empty():
        c = priority_queue.get()
        if c in closed:
            continue
        closed.add(c)
        visited_positions.append(c)

        if c == goal:
            path_to_goal = reconstruct_path(parent, goal)
            break

        for nb in neighbors(m, c):
            new_g = g_score[c] + 1.0
            if new_g < g_score.get(nb, float('inf')):
                g_score[nb] = new_g
                parent[nb] = c
                priority_queue.put(nb, new_g + heuristic(nb, goal))

    return visited_positions, path_to_goal


# DO NOT CHANGE THE LINES OF CODE BELOW
# -------------------------------------
# This part of the code calls the search algorithms implemented above and displays the results on the maze
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-b", "--bfs", help="Run BFS", action="store_true")
    parser.add_argument("-d", "--dfs", help="Run DFS", action="store_true")
    parser.add_argument("-a", "--astar", help="Run A* Search", action="store_true")

    args = parser.parse_args()

    m = build_maze()
    start = (m.rows, m.cols)
    goal = (1, 1)

    explored, path_to_goal = [], []
    algorithm_name = ""
    start_time = 0

    if args.bfs:
        algorithm_name = "Breadth-First Search (BFS)"
        print(f"Running {algorithm_name}...")
        start_time = time.time()
        explored, path_to_goal = BFS(m, start, goal)
    elif args.dfs:
        algorithm_name = "Depth-First Search (DFS)"
        print(f"Running {algorithm_name}...")
        start_time = time.time()
        explored, path_to_goal = DFS(m, start, goal)
    elif args.astar:
        algorithm_name = "A* Search"
        print(f"Running {algorithm_name}...")
        start_time = time.time()
        explored, path_to_goal = AStar(m, start, goal)
    else:
        print("No search algorithm specified. See help below.")
        parser.print_help()
        sys.exit()
    
    # --- Statistics Calculation and Printing ---
    if start_time > 0:
        end_time = time.time()
        execution_time = end_time - start_time
        path_length = len(path_to_goal)
        nodes_explored = len(explored)

        print("\n--- Search Algorithm Statistics ---")
        print(f"Algorithm: {algorithm_name}")
        print(f"Execution Time: {execution_time:.4f} seconds")
        print(f"Path Length: {path_length} steps")
        print(f"Path Length individual steps: {path_to_goal}")
        print(f"Nodes Explored: {nodes_explored} nodes")
        print(f"Nodes Explored list: {explored}")
        print("-------------------------------------\n")
    # -------------------------------------------

    # If a path was found, start visualization
    if path_to_goal:
        print("Starting visualization...")
        a = agent(m, ROWS, COLS, filled=True)
        b = agent(m, ROWS, COLS, color=COLOR.red)

        m.tracePath({a: explored}, delay=20)
        m.tracePath({b: path_to_goal}, delay=50)

        m.run()
    else:
        print("No path to the goal was found!")


if __name__ == "__main__":
    main()