
def compare_algorithms(results):
    successful = results[results["Success"] == True]

    if successful.empty:
        return "No algorithm found a valid path."

    fastest = successful.loc[
        successful["Execution Time (ms)"].idxmin(),
        "Algorithm"
    ]

    fewest_nodes = successful.loc[
        successful["Nodes Expanded"].idxmin(),
        "Algorithm"
    ]

    shortest_path = successful.loc[
        successful["Path Length"].idxmin(),
        "Algorithm"
    ]

    return {
        "Fastest Algorithm": fastest,
        "Fewest Nodes Expanded": fewest_nodes,
        "Shortest Path": shortest_path
    }
