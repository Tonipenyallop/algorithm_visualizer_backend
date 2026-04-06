from __future__ import annotations

import heapq
from collections import deque

from app.algorithms.base import Algorithm
from app.models import AlgorithmMeta, Complexity, Highlight, Step


def _make_grid(rows: int, cols: int, walls: list[list[int]], start: list[int], end: list[int]) -> list[list[str]]:
    grid = [["empty" for _ in range(cols)] for _ in range(rows)]
    for r, c in walls:
        grid[r][c] = "wall"
    grid[start[0]][start[1]] = "start"
    grid[end[0]][end[1]] = "end"
    return grid


def _grid_state(grid: list[list[str]], start: list[int], end: list[int]) -> dict:
    return {
        "grid": [row[:] for row in grid],
        "start": start,
        "end": end,
    }


_DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class GridBFS(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="grid-bfs",
            name="BFS (Grid)",
            category="pathfinding",
            complexity=Complexity(
                time={"best": "O(V+E)", "average": "O(V+E)", "worst": "O(V+E)"},
                space="O(V)",
            ),
            description="Explores grid cells level by level. Guarantees shortest path in unweighted grids.",
            interview_tips=[
                "BFS always finds shortest path in unweighted graphs/grids.",
                "Use deque for O(1) popleft.",
                "Track visited WHEN ENQUEUING, not when dequeuing, to avoid duplicates in queue.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "rows": 8,
            "cols": 8,
            "walls": [[1, 2], [2, 2], [3, 2], [3, 3], [3, 4], [5, 1], [5, 2], [5, 3]],
            "start": [0, 0],
            "end": [7, 7],
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        rows, cols = input_data["rows"], input_data["cols"]
        start = input_data["start"]
        end = input_data["end"]
        grid = _make_grid(rows, cols, input_data.get("walls", []), start, end)

        steps: list[Step] = []
        step_idx = 0
        queue: deque[tuple[int, int, list[tuple[int, int]]]] = deque([(start[0], start[1], [(start[0], start[1])])])
        visited = {(start[0], start[1])}

        while queue:
            r, c, path = queue.popleft()
            if grid[r][c] not in ("start", "end"):
                grid[r][c] = "visited"

            flat_idx = r * cols + c
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting cell ({r}, {c})",
                state=_grid_state(grid, start, end),
                highlights=[Highlight(indices=[flat_idx], color="primary", label="current")],
                action="visit",
            ))
            step_idx += 1

            if r == end[0] and c == end[1]:
                for pr, pc in path:
                    if grid[pr][pc] not in ("start", "end"):
                        grid[pr][pc] = "path"
                steps.append(self._step(
                    index=step_idx,
                    description=f"Path found! Length: {len(path)}",
                    state=_grid_state(grid, start, end),
                    highlights=[],
                    action="done",
                ))
                return steps

            for dr, dc in _DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] != "wall":
                    visited.add((nr, nc))
                    queue.append((nr, nc, path + [(nr, nc)]))

        steps.append(self._step(
            index=step_idx,
            description="No path found",
            state=_grid_state(grid, start, end),
            highlights=[],
            action="done",
        ))
        return steps


class GridDFS(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="grid-dfs",
            name="DFS (Grid)",
            category="pathfinding",
            complexity=Complexity(
                time={"best": "O(V+E)", "average": "O(V+E)", "worst": "O(V+E)"},
                space="O(V)",
            ),
            description="Explores grid cells by going as deep as possible before backtracking. Does NOT guarantee shortest path.",
            interview_tips=[
                "DFS does NOT guarantee shortest path — use BFS for that.",
                "DFS uses less memory than BFS in wide search spaces.",
                "Useful for maze generation and checking if a path exists.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "rows": 8,
            "cols": 8,
            "walls": [[1, 2], [2, 2], [3, 2], [3, 3], [3, 4], [5, 1], [5, 2], [5, 3]],
            "start": [0, 0],
            "end": [7, 7],
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        rows, cols = input_data["rows"], input_data["cols"]
        start = input_data["start"]
        end = input_data["end"]
        grid = _make_grid(rows, cols, input_data.get("walls", []), start, end)

        steps: list[Step] = []
        step_idx = 0
        stack: list[tuple[int, int, list[tuple[int, int]]]] = [(start[0], start[1], [(start[0], start[1])])]
        visited = {(start[0], start[1])}

        while stack:
            r, c, path = stack.pop()
            if grid[r][c] not in ("start", "end"):
                grid[r][c] = "visited"

            flat_idx = r * cols + c
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting cell ({r}, {c})",
                state=_grid_state(grid, start, end),
                highlights=[Highlight(indices=[flat_idx], color="primary", label="current")],
                action="visit",
            ))
            step_idx += 1

            if r == end[0] and c == end[1]:
                for pr, pc in path:
                    if grid[pr][pc] not in ("start", "end"):
                        grid[pr][pc] = "path"
                steps.append(self._step(
                    index=step_idx,
                    description=f"Path found! Length: {len(path)}",
                    state=_grid_state(grid, start, end),
                    highlights=[],
                    action="done",
                ))
                return steps

            for dr, dc in _DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] != "wall":
                    visited.add((nr, nc))
                    stack.append((nr, nc, path + [(nr, nc)]))

        steps.append(self._step(
            index=step_idx,
            description="No path found",
            state=_grid_state(grid, start, end),
            highlights=[],
            action="done",
        ))
        return steps


class GridAStar(Algorithm):
    def meta(self) -> AlgorithmMeta:
        return AlgorithmMeta(
            id="grid-astar",
            name="A* (Grid)",
            category="pathfinding",
            complexity=Complexity(
                time={"best": "O(E)", "average": "O(E log V)", "worst": "O(V²)"},
                space="O(V)",
            ),
            description="Uses Manhattan distance heuristic to guide grid search toward the goal efficiently.",
            interview_tips=[
                "Manhattan distance is the standard heuristic for grid pathfinding (no diagonals).",
                "A* is optimal if the heuristic is admissible.",
                "Explores far fewer cells than BFS in open grids.",
            ],
        )

    def default_input(self) -> dict:
        return {
            "rows": 8,
            "cols": 8,
            "walls": [[1, 2], [2, 2], [3, 2], [3, 3], [3, 4], [5, 1], [5, 2], [5, 3]],
            "start": [0, 0],
            "end": [7, 7],
        }

    def run(self, input_data: list | dict) -> list[Step]:
        assert isinstance(input_data, dict)
        rows, cols = input_data["rows"], input_data["cols"]
        start_pos = tuple(input_data["start"])
        end_pos = tuple(input_data["end"])
        grid = _make_grid(rows, cols, input_data.get("walls", []), input_data["start"], input_data["end"])

        def h(r: int, c: int) -> int:
            return abs(r - end_pos[0]) + abs(c - end_pos[1])

        steps: list[Step] = []
        step_idx = 0
        g_score: dict[tuple[int, int], float] = {start_pos: 0}
        f_score: dict[tuple[int, int], float] = {start_pos: h(*start_pos)}
        came_from: dict[tuple[int, int], tuple[int, int]] = {}
        heap: list[tuple[float, int, int]] = [(f_score[start_pos], start_pos[0], start_pos[1])]
        visited: set[tuple[int, int]] = set()
        counter = 0  # tiebreaker

        while heap:
            _, r, c = heapq.heappop(heap)
            if (r, c) in visited:
                continue
            visited.add((r, c))

            if grid[r][c] not in ("start", "end"):
                grid[r][c] = "visited"

            flat_idx = r * cols + c
            steps.append(self._step(
                index=step_idx,
                description=f"Visiting ({r},{c}) g={g_score[(r,c)]:.0f} f={f_score[(r,c)]:.0f}",
                state=_grid_state(grid, input_data["start"], input_data["end"]),
                highlights=[Highlight(indices=[flat_idx], color="primary", label="current")],
                action="visit",
            ))
            step_idx += 1

            if (r, c) == end_pos:
                # Reconstruct path
                path_cell = end_pos
                while path_cell in came_from:
                    pr, pc = path_cell
                    if grid[pr][pc] not in ("start", "end"):
                        grid[pr][pc] = "path"
                    path_cell = came_from[path_cell]
                steps.append(self._step(
                    index=step_idx,
                    description=f"Path found! Cost: {g_score[end_pos]:.0f}",
                    state=_grid_state(grid, input_data["start"], input_data["end"]),
                    highlights=[],
                    action="done",
                ))
                return steps

            for dr, dc in _DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited and grid[nr][nc] != "wall":
                    tentative_g = g_score[(r, c)] + 1
                    if tentative_g < g_score.get((nr, nc), float("inf")):
                        came_from[(nr, nc)] = (r, c)
                        g_score[(nr, nc)] = tentative_g
                        f_score[(nr, nc)] = tentative_g + h(nr, nc)
                        counter += 1
                        heapq.heappush(heap, (f_score[(nr, nc)], nr, nc))

        steps.append(self._step(
            index=step_idx,
            description="No path found",
            state=_grid_state(grid, input_data["start"], input_data["end"]),
            highlights=[],
            action="done",
        ))
        return steps
