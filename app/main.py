
import sys
from pathlib import Path
import random

# --------------------------------------------------
# PROJECT ROOT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# IMPORTS
# --------------------------------------------------

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

from environment.grid import Grid

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.astar import astar

from evaluation.benchmark import run_benchmark
from evaluation.metrics import compare_algorithms

from assistant.llm_explainer import explain_benchmark


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Intelligent Grid Pathfinding",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🧠 Intelligent Grid Pathfinding System")

st.subheader(
    "Uninformed vs Informed Search Algorithm Benchmark"
)

st.markdown("""
Compare three classical AI search algorithms:

- **BFS:** Breadth-First Search
- **DFS:** Depth-First Search
- **A*:** Heuristic-based Informed Search

Analyze execution time, nodes expanded, path length,
and memory consumption.
""")

st.divider()


# --------------------------------------------------
# SIDEBAR CONFIGURATION
# --------------------------------------------------

st.sidebar.title("⚙️ Configuration")

st.sidebar.subheader("Grid Settings")

grid_size = st.sidebar.slider(
    "Grid Dimensions",
    min_value=5,
    max_value=40,
    value=20
)

obstacle_density = st.sidebar.slider(
    "Obstacle Density (%)",
    min_value=0,
    max_value=40,
    value=15
)

seed = st.sidebar.number_input(
    "Random Seed",
    min_value=0,
    max_value=10000,
    value=42
)

repetitions = st.sidebar.selectbox(
    "Benchmark Repetitions",
    options=[1, 3, 5, 10],
    index=2
)


# --------------------------------------------------
# GRID GENERATION
# --------------------------------------------------

random_generator = random.Random(seed)

start = (0, 0)
goal = (grid_size - 1, grid_size - 1)

obstacles = set()

for row in range(grid_size):
    for col in range(grid_size):

        position = (row, col)

        if position in (start, goal):
            continue

        if random_generator.random() < obstacle_density / 100:
            obstacles.add(position)


grid = Grid(
    rows=grid_size,
    cols=grid_size,
    start=start,
    goal=goal,
    obstacles=obstacles
)


# --------------------------------------------------
# GRID INFORMATION
# --------------------------------------------------

st.header("🌍 Grid Environment")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Grid Size",
    f"{grid_size} × {grid_size}"
)

col2.metric(
    "Total Cells",
    grid_size * grid_size
)

col3.metric(
    "Obstacles",
    len(obstacles)
)

st.caption(
    "Blue = Start | Red = Goal | Black = Obstacles | "
    "Green = Final Path"
)


# --------------------------------------------------
# ALGORITHM SELECTION
# --------------------------------------------------

algorithms = {
    "BFS": bfs,
    "DFS": dfs,
    "A*": astar
}

st.header("🔍 Search Algorithm")

selected_algorithm = st.selectbox(
    "Select Algorithm",
    options=list(algorithms.keys())
)

if st.button(
    "🚀 Run Selected Algorithm",
    type="primary",
    use_container_width=True
):

    with st.spinner(
        f"Running {selected_algorithm}..."
    ):

        result = algorithms[selected_algorithm](grid)

        st.session_state["selected_result"] = result
        st.session_state["selected_grid_size"] = grid_size
        st.session_state["selected_seed"] = seed
        st.session_state["selected_density"] = obstacle_density


# --------------------------------------------------
# DISPLAY SELECTED ALGORITHM RESULT
# --------------------------------------------------

if "selected_result" in st.session_state:

    result = st.session_state["selected_result"]

    same_grid = (
        st.session_state["selected_grid_size"] == grid_size
        and st.session_state["selected_seed"] == seed
        and st.session_state["selected_density"] == obstacle_density
    )

    if same_grid:

        st.subheader("📌 Search Result")

        if result["success"]:
            st.success("Path found successfully!")
        else:
            st.error("No valid path exists.")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Algorithm",
            result["algorithm"]
        )

        col2.metric(
            "Nodes Expanded",
            result["nodes_expanded"]
        )

        col3.metric(
            "Path Length",
            result["path_length"]
        )

        # ------------------------------------------
        # GRID VISUALIZATION
        # ------------------------------------------

        matrix = np.zeros(
            (grid.rows, grid.cols),
            dtype=int
        )

        for row, col in grid.obstacles:
            matrix[row, col] = 1

        for row, col in result["path"]:
            matrix[row, col] = 2

        matrix[start] = 3
        matrix[goal] = 4

        fig, ax = plt.subplots(figsize=(9, 8))

        cmap = plt.matplotlib.colors.ListedColormap([
            "white",
            "black",
            "limegreen",
            "dodgerblue",
            "red"
        ])

        ax.imshow(
            matrix,
            cmap=cmap,
            vmin=0,
            vmax=4
        )

        ax.set_xticks(range(grid.cols))
        ax.set_yticks(range(grid.rows))

        ax.set_title(
            f"{result['algorithm']} Pathfinding Visualization"
        )

        ax.grid(
            True,
            color="gray",
            linewidth=0.4
        )

        st.pyplot(fig)
        plt.close(fig)

    else:
        st.info(
            "Grid settings changed. Run the selected algorithm again."
        )


# --------------------------------------------------
# BENCHMARKING SECTION
# --------------------------------------------------

st.divider()

st.header("📊 Algorithm Performance Benchmark")

st.write(
    "Run all three algorithms on the same grid "
    "to compare their performance."
)

if st.button(
    "⚡ Run Complete Benchmark",
    use_container_width=True
):

    with st.spinner(
        "Benchmarking BFS, DFS and A*..."
    ):

        benchmark_results = run_benchmark(
            grid,
            repetitions=repetitions
        )

        st.session_state["benchmark_results"] = benchmark_results
        st.session_state["benchmark_grid_size"] = grid_size
        st.session_state["benchmark_seed"] = seed
        st.session_state["benchmark_density"] = obstacle_density

        # Clear previous AI explanation
        st.session_state.pop("ai_explanation", None)


# --------------------------------------------------
# DISPLAY BENCHMARK RESULTS
# --------------------------------------------------

if "benchmark_results" in st.session_state:

    results = st.session_state["benchmark_results"]

    same_benchmark_grid = (
        st.session_state["benchmark_grid_size"] == grid_size
        and st.session_state["benchmark_seed"] == seed
        and st.session_state["benchmark_density"] == obstacle_density
    )

    if same_benchmark_grid:

        st.subheader("📋 Benchmark Results")

        st.dataframe(
            results,
            use_container_width=True,
            hide_index=True
        )

        # ------------------------------------------
        # EXECUTION TIME CHART
        # ------------------------------------------

        st.subheader("⏱️ Execution Time Comparison")

        st.bar_chart(
            results.set_index("Algorithm")[
                "Execution Time (ms)"
            ]
        )

        # ------------------------------------------
        # NODES EXPANDED CHART
        # ------------------------------------------

        st.subheader("🔍 Nodes Expanded Comparison")

        st.bar_chart(
            results.set_index("Algorithm")[
                "Nodes Expanded"
            ]
        )

        # ------------------------------------------
        # PATH LENGTH CHART
        # ------------------------------------------

        st.subheader("🛤️ Path Length Comparison")

        st.bar_chart(
            results.set_index("Algorithm")[
                "Path Length"
            ]
        )

        # ------------------------------------------
        # MEMORY CHART
        # ------------------------------------------

        st.subheader("💾 Memory Consumption Comparison")

        st.bar_chart(
            results.set_index("Algorithm")[
                "Memory (KB)"
            ]
        )

        # ------------------------------------------
        # AUTOMATIC ANALYSIS
        # ------------------------------------------

        st.subheader("🏆 Performance Summary")

        comparison = compare_algorithms(results)

        if isinstance(comparison, dict):

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Fastest Algorithm",
                comparison["Fastest Algorithm"]
            )

            col2.metric(
                "Fewest Nodes",
                comparison["Fewest Nodes Expanded"]
            )

            col3.metric(
                "Shortest Path",
                comparison["Shortest Path"]
            )

        else:
            st.warning(comparison)

        # ------------------------------------------
        # CSV DOWNLOAD
        # ------------------------------------------

        csv_data = results.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download Benchmark CSV",
            data=csv_data,
            file_name="pathfinding_benchmark.csv",
            mime="text/csv",
            use_container_width=True
        )

        # ------------------------------------------
        # GENAI EXPLANATION
        # ------------------------------------------

        st.divider()

        st.header("🤖 GenAI Search Analysis Assistant")

        st.write(
            "Ask the AI assistant to interpret the actual "
            "benchmark results and explain algorithm behavior."
        )

        if st.button(
            "✨ Generate AI Explanation",
            use_container_width=True
        ):

            with st.spinner(
                "AI is analyzing the benchmark results..."
            ):

                try:

                    explanation = explain_benchmark(results)

                    st.session_state["ai_explanation"] = explanation

                except Exception as error:

                    st.error(
                        f"GenAI explanation failed: {error}"
                    )

        if "ai_explanation" in st.session_state:

            st.markdown("### 🧠 AI Analysis")

            st.markdown(
                st.session_state["ai_explanation"]
            )

    else:

        st.info(
            "Grid settings changed. Run a new benchmark "
            "to generate updated results."
        )


# --------------------------------------------------
# ALGORITHM THEORY
# --------------------------------------------------

with st.expander("📚 Understand the Algorithms"):

    st.markdown("""
    ### 1. Breadth-First Search (BFS)

    - Uninformed search algorithm.
    - Uses FIFO queue.
    - Explores nodes level by level.
    - Finds the shortest path in an unweighted grid.

    ### 2. Depth-First Search (DFS)

    - Uninformed search algorithm.
    - Uses LIFO stack.
    - Explores deeply before backtracking.
    - Does not guarantee the shortest path.

    ### 3. A* Search

    - Informed search algorithm.
    - Uses a priority queue.
    - Combines actual cost and estimated cost.

    Formula:

    `f(n) = g(n) + h(n)`

    Where:

    - `g(n)` = Actual cost from start.
    - `h(n)` = Estimated distance to goal.
    - `f(n)` = Estimated total path cost.

    Our A* implementation uses Manhattan distance as its heuristic.
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div style="text-align:center">
        <h4>Intelligent Grid Pathfinding System</h4>
        <p>BFS | DFS | A* | Benchmarking | GenAI Analysis</p>
        <p>AI Search Algorithm Engineering Project</p>
    </div>
    """,
    unsafe_allow_html=True
)
