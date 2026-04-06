from __future__ import annotations

from app.algorithms.base import Algorithm
from app.algorithms.graph import GraphAStar, GraphBFS, GraphDFS, GraphDijkstra
from app.algorithms.pathfinding import GridAStar, GridBFS, GridDFS
from app.algorithms.sorting import (
    BubbleSort,
    InsertionSort,
    MergeSort,
    QuickSort,
    SelectionSort,
)
from app.algorithms.tree import (
    BSTInsert,
    BSTSearch,
    InorderTraversal,
    PostorderTraversal,
    PreorderTraversal,
)

_ALGORITHMS: dict[str, Algorithm] = {}


def _register(algo: Algorithm) -> None:
    _ALGORITHMS[algo.meta().id] = algo


# Register all algorithms
for cls in [
    BubbleSort, SelectionSort, InsertionSort, MergeSort, QuickSort,
    GraphBFS, GraphDFS, GraphDijkstra, GraphAStar,
    BSTInsert, BSTSearch, InorderTraversal, PreorderTraversal, PostorderTraversal,
    GridBFS, GridDFS, GridAStar,
]:
    _register(cls())


def get_all() -> list[Algorithm]:
    return list(_ALGORITHMS.values())


def get_by_id(algorithm_id: str) -> Algorithm | None:
    return _ALGORITHMS.get(algorithm_id)


def get_by_category(category: str) -> list[Algorithm]:
    return [a for a in _ALGORITHMS.values() if a.meta().category == category]
