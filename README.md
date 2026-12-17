# Intelligent Grid Pathfinding: Uninformed vs Informed Search

An interactive Artificial Intelligence project that implements and compares **Breadth-First Search (BFS), Depth-First Search (DFS), and A* Search** for solving grid-based pathfinding problems. The system visualizes search paths, benchmarks algorithm performance, and uses a Groq-powered GenAI assistant to explain benchmark results.

## Project Overview

Pathfinding is a fundamental problem in Artificial Intelligence and robotics. Finding an optimal path between two locations while avoiding obstacles requires an efficient search strategy.

This project provides an interactive environment where users can:
- Generate customizable grids with obstacles.
- Select and execute BFS, DFS, or A*.
- Visualize the discovered path.
- Compare algorithms using performance metrics.
- Generate AI-powered explanations of benchmark results.

## Key Features

- **Multiple Search Algorithms:** BFS, DFS, and A*.
- **Interactive Grid Environment:** Customizable grid size, obstacle density, and random seed.
- **Path Visualization:** Displays the start position, goal, obstacles, and discovered path.
- **Performance Benchmarking:** Measures execution time, nodes expanded, path length, and memory consumption.
- **Algorithm Comparison:** Identifies the fastest algorithm, the algorithm expanding the fewest nodes, and the shortest path.
- **GenAI Explanation Assistant:** Uses the Groq API to generate technical explanations of benchmark results.
- **CSV Export:** Download benchmark results for further analysis.
- **Automated Testing:** Unit tests validate grid operations, search algorithms, and benchmarking.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Interactive web application |
| NumPy | Numerical operations |
| Matplotlib | Grid and path visualization |
| Pandas | Benchmark data processing |
| Pytest | Automated testing |
| Groq API | GenAI-powered benchmark explanations |
| OpenAI Python SDK | Groq API integration |
| python-dotenv | Environment variable management |

## Search Algorithms

### 1. Breadth-First Search (BFS)

BFS explores nodes level by level using a queue.

- Uses a FIFO queue.
- Explores all neighboring nodes before moving to the next level.
- Guarantees the shortest path in an unweighted grid.
- Can consume more memory because it stores frontier nodes.

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

### 2. Depth-First Search (DFS)

DFS explores one branch as deeply as possible before backtracking.

- Uses a stack.
- Explores deeply before exploring alternative paths.
- Does not guarantee the shortest path.
- Can use less memory than BFS in some search spaces.

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

### 3. A* Search

A* combines the actual cost of reaching a node with a heuristic estimate of the remaining distance.

It uses the evaluation function:

f(n) = g(n) + h(n)

Where:
- g(n): Actual cost from the starting node to the current node.
- h(n): Estimated cost from the current node to the goal.
- f(n): Estimated total path cost.

This project uses the **Manhattan Distance heuristic**:

h(n) = |x₁ - x₂| + |y₁ - y₂|

For a four-directional, unit-cost grid, Manhattan distance is an admissible heuristic and A* can find an optimal path.

**Time Complexity:** Depends on the search space and heuristic; worst-case performance can be exponential.

**Space Complexity:** O(V) for the stored search state in this implementation.

## Architecture

```text
Intelligent-Grid-Pathfinding/
│
├── algorithms/
│   ├── __init__.py
│   ├── bfs.py
│   ├── dfs.py
│   └── astar.py
│
├── environment/
│   ├── __init__.py
│   └── grid.py
│
├── evaluation/
│   ├── __init__.py
│   ├── benchmark.py
│   └── metrics.py
│
├── visualization/
│   ├── __init__.py
│   └── grid_visualizer.py
│
├── assistant/
│   ├── __init__.py
│   └── llm_explainer.py
│
├── app/
│   └── main.py
│
├── tests/
│   ├── test_grid.py
│   ├── test_bfs.py
│   ├── test_dfs.py
│   ├── test_astar.py
│   └── test_benchmark.py
│
├── results/
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── main.py
```

## Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- Groq API key (for GenAI explanations)

### 1. Clone the Repository

```bash
git clone https://github.com/gayathriravikumar10a-dotcom/Intelligent-Grid-Pathfinding.git
cd Intelligent-Grid-Pathfinding
```

### 2. Create a Virtual Environment

Windows:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get an API key from [Groq Console](https://console.groq.com/).

Never commit your `.env` file or expose your API key.

### 5. Run the Application

```bash
streamlit run app/main.py
```

The application will open in your browser. If it does not open automatically, visit:

```text
http://localhost:8501
```

## How to Use

1. Launch the Streamlit application.
2. Configure the grid dimensions.
3. Set the obstacle density and random seed.
4. Choose a search algorithm.
5. Run the pathfinding algorithm.
6. Observe the generated path and explored nodes.
7. Run the benchmark to compare BFS, DFS, and A*.
8. Examine execution time, memory consumption, nodes expanded, and path length.
9. Click **Generate AI Explanation** to receive a GenAI-powered analysis.
10. Download the benchmark results as a CSV file.

## Performance Evaluation

The project evaluates algorithms using four metrics:

| Metric | Description |
|---|---|
| Execution Time | Time taken to find a path |
| Nodes Expanded | Number of nodes explored |
| Path Length | Number of steps in the resulting path |
| Memory Consumption | Peak traced Python memory during execution |

The benchmark executes each algorithm multiple times and calculates average execution time and memory consumption.

Results may vary depending on grid configuration, obstacle placement, hardware, and execution conditions.

## GenAI Integration

The project integrates a Large Language Model through the Groq API.

The GenAI assistant:
- Receives actual benchmark results.
- Analyzes algorithm performance.
- Explains differences between uninformed and informed search.
- Explains why A* uses the Manhattan heuristic.
- Produces a technical conclusion in beginner-friendly language.

**Important:** BFS, DFS, and A* perform the actual pathfinding. The LLM does not replace these algorithms; it interprets and explains their benchmark results.

## Running Tests

Run all unit tests:

```bash
pytest -v
```

Run an individual test module:

```bash
pytest tests/test_bfs.py -v
```

## Learning Outcomes

Through this project, the following Artificial Intelligence concepts are demonstrated:

- Uninformed search strategies.
- Informed search strategies.
- State-space representation.
- Frontier management using queues and stacks.
- Heuristic-based search.
- Path reconstruction.
- Algorithm complexity.
- Performance benchmarking.
- GenAI integration using an API.
- Interactive application development.

## Future Enhancements

- Support for diagonal movement.
- Weighted grids and terrain costs.
- Additional algorithms such as Dijkstra's Search and Greedy Best-First Search.
- Animated visualization of node exploration.
- Larger benchmark datasets.
- Downloadable benchmark reports.

## Author

**Gayathri R**

GitHub: [gayathriravikumar10a-dotcom](https://github.com/gayathriravikumar10a-dotcom)

---

*Developed as an Artificial Intelligence project to demonstrate and compare classical search algorithms with interactive visualization, performance evaluation, and Generative AI integration.*
