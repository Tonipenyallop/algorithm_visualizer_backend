from __future__ import annotations

import heapq
import math
from collections import deque

from app.algorithms.base import Algorithm
from app.models import AlgorithmMeta, Complexity, Highlight, Step


def _build_adjacency(edges: list[dict], directed: bool = False) -> dict[str, list[tuple[str, float]]]:
    adj: dict[str, list[tuple[str, float]]] = {}
    for e in edges:
        w = e.get("weight", 1)
        adj.setdefault(e["from"], []).append((e["to"], w))
        if not directed:
            adj.setdefault(e["to"], []).append((e["from"], w))
    return adj


def _node_positions(input_data: dict) -> dict[str, list[float]]:
    """Return node positions from input or generate circular layout."""
    if "positions" in input_data:
        return input_data["positions"]
    nodes = input_data["nodes"]
    n = len(nodes)
    positions = {}
    for i, node in enumerate(nodes):
        angle = 2 * math.pi * i / n
        positions[node] = [round(200 + 150 * math.cos(angle), 1), round(200 + 150 * math.sin(angle), 1)]
    return positions


def _graph_state(
    input_data: dict,
    positions: dict[str, list[float]],
    visited: list[str],
    queue: list[str],
    distances: dict[str, float] | None = None,
) -> dict:
    state: dict = {
        "nodes": [{"id": n, "x": positions[n][0], "y": positions[n][1]} for n in input_data["nodes"]],
        "edges": input_data["edges"],
        "visited": list(visited),
        "queue": list(queue),
    }
    if distances is not None:
        state["distances"] = {k: v if v != float("inf") else -1 for k, v in distances.items()}
    return state


class GraphBFS(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="graph-bfs",
            name="BFS (Graph)",
            category="graph",
            complexity=Complexity(
                time={"best": "O(V+E)", "average": "O(V+E)", "worst": "O(V+E)"},
                space="O(V)",
            ),
            description="Explores all neighbors at the current depth before moving to the next level.",
            interview_tips=[
                "Use for shortest path in unweighted graphs.",
                "Level-order traversal of trees is BFS.",
                "Common pattern: BFS + visited set to avoid cycles.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "nodes": ["A", "B", "C", "D", "E"],
            "edges": [
                {"from": "A", "to": "B", "weight": 1},
                {"from": "A", "to": "C", "weight": 1},
                {"from": "B", "to": "D", "weight": 1},
                {"from": "C", "to": "E", "weight": 1},
                {"from": "D", "to": "E", "weight": 1},
            ],
            "start": "A",
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        adj = _build_adjacency(input_data["edges"])
        positions = _node_positions(input_data)
        start = input_data["start"]

        steps: list[Step] = []
        step_idx = 0
        visited: list[str] = []
        queue = deque([start])

        while queue:
            node = queue.popleft()
            if node in visited:
                continue
            visited.append(node)

            node_idx = input_data["nodes"].index(node)
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting node {node}",
                state=_graph_state(input_data, positions, visited, list(queue)),
                highlights=[Highlight(indices=[node_idx], color="primary", label="visiting")],
                action="visit",
            ))
            step_idx += 1

            for neighbor, _ in adj.get(node, []):
                if neighbor not in visited:
                    queue.append(neighbor)
                    n_idx = input_data["nodes"].index(neighbor)
                    steps.append(self._step(
                        index=step_idx,
                        description=f"Enqueuing neighbor {neighbor}",
                        state=_graph_state(input_data, positions, visited, list(queue)),
                        highlights=[Highlight(indices=[n_idx], color="secondary", label="enqueued")],
                        action="enqueue",
                    ))
                    step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="BFS complete",
            state=_graph_state(input_data, positions, visited, []),
            highlights=[],
            action="done",
        ))
        return steps


class GraphDFS(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="graph-dfs",
            name="DFS (Graph)",
            category="graph",
            complexity=Complexity(
                time={"best": "O(V+E)", "average": "O(V+E)", "worst": "O(V+E)"},
                space="O(V)",
            ),
            description="Explores as far as possible along each branch before backtracking.",
            interview_tips=[
                "Use for cycle detection, topological sort, connected components.",
                "Recursive or iterative with a stack.",
                "DFS on a tree gives pre/in/post-order traversals.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "nodes": ["A", "B", "C", "D", "E"],
            "edges": [
                {"from": "A", "to": "B", "weight": 1},
                {"from": "A", "to": "C", "weight": 1},
                {"from": "B", "to": "D", "weight": 1},
                {"from": "C", "to": "E", "weight": 1},
            ],
            "start": "A",
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        adj = _build_adjacency(input_data["edges"])
        positions = _node_positions(input_data)
        start = input_data["start"]

        steps: list[Step] = []
        step_idx = 0
        visited: list[str] = []
        stack = [start]

        while stack:
            node = stack.pop()
            if node in visited:
                continue
            visited.append(node)

            node_idx = input_data["nodes"].index(node)
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting node {node}",
                state=_graph_state(input_data, positions, visited, stack),
                highlights=[Highlight(indices=[node_idx], color="primary", label="visiting")],
                action="visit",
            ))
            step_idx += 1

            for neighbor, _ in reversed(adj.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

        steps.append(self._step(
            index=step_idx,
            description="DFS complete",
            state=_graph_state(input_data, positions, visited, []),
            highlights=[],
            action="done",
        ))
        return steps


class GraphDijkstra(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="graph-dijkstra",
            name="Dijkstra's Algorithm",
            category="graph",
            complexity=Complexity(
                time={"best": "O((V+E) log V)", "average": "O((V+E) log V)", "worst": "O((V+E) log V)"},
                space="O(V)",
            ),
            description="Finds shortest paths from a source node to all other nodes in a weighted graph with non-negative weights.",
            interview_tips=[
                "Cannot handle negative edge weights — use Bellman-Ford for that.",
                "Uses a priority queue (min-heap) for efficiency.",
                "Greedy algorithm: always processes the closest unvisited node.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "nodes": ["A", "B", "C", "D", "E"],
            "edges": [
                {"from": "A", "to": "B", "weight": 4},
                {"from": "A", "to": "C", "weight": 2},
                {"from": "B", "to": "D", "weight": 3},
                {"from": "B", "to": "C", "weight": 1},
                {"from": "C", "to": "D", "weight": 8},
                {"from": "C", "to": "E", "weight": 5},
                {"from": "D", "to": "E", "weight": 2},
            ],
            "start": "A",
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        adj = _build_adjacency(input_data["edges"])
        positions = _node_positions(input_data)
        start = input_data["start"]
        nodes = input_data["nodes"]

        steps: list[Step] = []
        step_idx = 0
        visited: list[str] = []
        distances: dict[str, float] = {n: float("inf") for n in nodes}
        distances[start] = 0
        heap: list[tuple[float, str]] = [(0, start)]

        while heap:
            dist, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.append(node)

            node_idx = nodes.index(node)
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting {node} (distance={dist})",
                state=_graph_state(input_data, positions, visited, [n for _, n in heap], distances),
                highlights=[Highlight(indices=[node_idx], color="primary", label=f"d={dist}")],
                action="visit",
            ))
            step_idx += 1

            for neighbor, weight in adj.get(node, []):
                new_dist = dist + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    heapq.heappush(heap, (new_dist, neighbor))
                    n_idx = nodes.index(neighbor)
                    steps.append(self._step(
                        index=step_idx,
                        description=f"Updated distance to {neighbor}: {new_dist}",
                        state=_graph_state(input_data, positions, visited, [n for _, n in heap], distances),
                        highlights=[Highlight(indices=[n_idx], color="secondary", label=f"d={new_dist}")],
                        action="enqueue",
                    ))
                    step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="Dijkstra complete",
            state=_graph_state(input_data, positions, visited, [], distances),
            highlights=[],
            action="done",
        ))
        return steps


class GraphAStar(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="graph-astar",
            name="A* (Graph)",
            category="graph",
            complexity=Complexity(
                time={"best": "O(E)", "average": "O(E log V)", "worst": "O(V²)"},
                space="O(V)",
            ),
            description="Like Dijkstra but uses a heuristic to guide search toward the goal, making it faster for pathfinding.",
            interview_tips=[
                "A* = Dijkstra + heuristic. With h=0, A* becomes Dijkstra.",
                "Heuristic must be admissible (never overestimate) for optimal path.",
                "Common heuristics: Euclidean distance, Manhattan distance.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "nodes": ["A", "B", "C", "D", "E"],
            "edges": [
                {"from": "A", "to": "B", "weight": 4},
                {"from": "A", "to": "C", "weight": 2},
                {"from": "B", "to": "D", "weight": 3},
                {"from": "C", "to": "D", "weight": 4},
                {"from": "C", "to": "E", "weight": 5},
                {"from": "D", "to": "E", "weight": 1},
            ],
            "start": "A",
            "end": "E",
            "positions": {"A": [0, 0], "B": [2, 0], "C": [1, 2], "D": [3, 2], "E": [4, 1]},
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        adj = _build_adjacency(input_data["edges"])
        positions = _node_positions(input_data)
        start = input_data["start"]
        end = input_data.get("end", input_data["nodes"][-1])
        nodes = input_data["nodes"]

        def heuristic(a: str, b: str) -> float:
            ax, ay = positions[a]
            bx, by = positions[b]
            return math.sqrt((ax - bx) ** 2 + (ay - by) ** 2)

        steps: list[Step] = []
        step_idx = 0
        visited: list[str] = []
        g_score: dict[str, float] = {n: float("inf") for n in nodes}
        g_score[start] = 0
        f_score: dict[str, float] = {n: float("inf") for n in nodes}
        f_score[start] = heuristic(start, end)
        heap: list[tuple[float, str]] = [(f_score[start], start)]

        while heap:
            _, node = heapq.heappop(heap)
            if node in visited:
                continue
            visited.append(node)

            node_idx = nodes.index(node)
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting {node} (g={g_score[node]:.1f}, f={f_score[node]:.1f})",
                state=_graph_state(input_data, positions, visited, [n for _, n in heap], g_score),
                highlights=[Highlight(indices=[node_idx], color="primary", label="visiting")],
                action="visit",
            ))
            step_idx += 1

            if node == end:
                steps.append(self._step(
                    index=step_idx,
                    description=f"Reached goal {end}!",
                    state=_graph_state(input_data, positions, visited, [], g_score),
                    highlights=[Highlight(indices=[node_idx], color="success", label="goal")],
                    action="done",
                ))
                return steps

            for neighbor, weight in adj.get(node, []):
                tentative_g = g_score[node] + weight
                if tentative_g < g_score[neighbor]:
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + heuristic(neighbor, end)
                    heapq.heappush(heap, (f_score[neighbor], neighbor))
                    n_idx = nodes.index(neighbor)
                    steps.append(self._step(
                        index=step_idx,
                        description=f"Updated {neighbor}: g={tentative_g:.1f}, f={f_score[neighbor]:.1f}",
                        state=_graph_state(input_data, positions, visited, [n for _, n in heap], g_score),
                        highlights=[Highlight(indices=[n_idx], color="secondary", label=f"f={f_score[neighbor]:.1f}")],
                        action="enqueue",
                    ))
                    step_idx += 1

        steps.append(self._step(
            index=step_idx,
            description="A* complete — no path found",
            state=_graph_state(input_data, positions, visited, [], g_score),
            highlights=[],
            action="done",
        ))
        return steps
