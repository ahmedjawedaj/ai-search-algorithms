# AI Search Algorithms

A collection of classical AI search algorithms and game theory implementations in Python.

## Contents

### Search Algorithms (`Search/`)
Implementations of graph search algorithms for maze navigation:

- **DFS (Depth-First Search)** - Explores paths deeply before backtracking
- **BFS (Breadth-First Search)** - Explores level by level, guarantees shortest path
- **A\* Search** - Informed search using Euclidean distance heuristic

#### Files
- `search.py` - Main implementation with CLI interface
- `astar_pathfinding.ipynb` - A* on real-world maps using OpenStreetMap
- `maze_visual.py` - Tkinter-based maze visualization
- `maze_config.csv` - 20x20 maze layout
- `sanity.py` - Test/validation script

#### Usage
```bash
# Run DFS
python Search/search.py -d

# Run BFS
python Search/search.py -b

# Run A*
python Search/search.py -a
```

---

### Minimax Game (`minimax/`)
A two-player number subtraction game with an AI opponent using **Minimax with Alpha-Beta Pruning**.

#### Game Rules
- Start with number 16
- Players alternate subtracting 1, 2, or 3
- Player who reaches 0 wins

#### Usage
```bash
python minimax/main.py
```

---

## Requirements
- Python 3.8+
- For search visualization: `tkinter`
- For A* notebook: `osmnx`, `networkx`, `matplotlib`

## Performance Comparison

| Algorithm | Time | Nodes Explored | Path Length |
|-----------|------|----------------|-------------|
| DFS | 0.0002s | 140 | 107 (suboptimal) |
| BFS | 0.0003s | 396 | 39 (optimal) |
| A* | 0.0003s | 240 | 39 (optimal) |

A* and BFS both return the optimal path. DFS is fastest but doesn't guarantee shortest path.
