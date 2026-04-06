from app.algorithms.graph import GraphBFS, GraphDFS, GraphDijkstra, GraphAStar


SIMPLE_GRAPH = {
    "nodes": ["A", "B", "C", "D"],
    "edges": [
        {"from": "A", "to": "B", "weight": 1},
        {"from": "A", "to": "C", "weight": 4},
        {"from": "B", "to": "C", "weight": 2},
        {"from": "B", "to": "D", "weight": 5},
        {"from": "C", "to": "D", "weight": 1},
    ],
    "start": "A",
}


def test_graph_bfs_returns_steps():
    algo = GraphBFS()
    result = algo.run(SIMPLE_GRAPH)
    assert len(result) > 0
    actions = {s.action for s in result}
    assert "visit" in actions


def test_graph_bfs_visits_all_nodes():
    algo = GraphBFS()
    result = algo.run(SIMPLE_GRAPH)
    visited = set()
    for step in result:
        if "visited" in step.state:
            visited.update(step.state["visited"])
    assert visited == {"A", "B", "C", "D"}


def test_graph_dfs_returns_steps():
    algo = GraphDFS()
    result = algo.run(SIMPLE_GRAPH)
    assert len(result) > 0


def test_graph_dijkstra_returns_steps():
    algo = GraphDijkstra()
    result = algo.run(SIMPLE_GRAPH)
    assert len(result) > 0
    # Should have distances in final state
    last = result[-1]
    assert "distances" in last.state


def test_graph_astar_returns_steps():
    graph_with_positions = {
        "nodes": ["A", "B", "C", "D"],
        "edges": [
            {"from": "A", "to": "B", "weight": 1},
            {"from": "B", "to": "C", "weight": 1},
            {"from": "C", "to": "D", "weight": 1},
            {"from": "A", "to": "D", "weight": 10},
        ],
        "start": "A",
        "end": "D",
        "positions": {"A": [0, 0], "B": [1, 0], "C": [1, 1], "D": [0, 1]},
    }
    algo = GraphAStar()
    result = algo.run(graph_with_positions)
    assert len(result) > 0


def test_all_graph_have_meta():
    for cls in [GraphBFS, GraphDFS, GraphDijkstra, GraphAStar]:
        meta = cls().meta()
        assert meta.category == "graph"
        assert meta.id
        assert len(meta.interview_tips) > 0


def test_all_graph_have_default_input():
    for cls in [GraphBFS, GraphDFS, GraphDijkstra, GraphAStar]:
        default = cls().default_input()
        assert "nodes" in default
        assert "edges" in default
