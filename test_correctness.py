
import random
from graph_generator import generate_graph
from dijkstra import dijkstra
from shortest_paths import shortest_paths

sizes = [10, 20, 50, 100, 250]

for n in sizes:
    random.seed(42)
    m = 3 * n

    graph = generate_graph(n, m)

    dijkstra_results = dijkstra(graph, 0)
    bmssp_results = shortest_paths(graph, 0)

    mismatches = [
        v for v in graph
        if dijkstra_results[v] != bmssp_results[v]
    ]

    print(f"Vertices: {n}")
    print(f"Edges: {m}")
    print(f"Matching results: {len(mismatches) == 0}")
    print(f"Incorrect distances: {len(mismatches)}")
    print("--------------------")
