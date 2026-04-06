from app.algorithms.pathfinding import GridBFS, GridDFS, GridAStar


SIMPLE_GRID = {
    "rows": 5,
    "cols": 5,
    "walls": [[1, 1], [1, 2], [1, 3]],
    "start": [0, 0],
    "end": [4, 4],
}


def test_grid_bfs_returns_steps():
    algo = GridBFS()
    result = algo.run(SIMPLE_GRID)
    assert len(result) > 0
    last = result[-1]
    assert "grid" in last.state


def test_grid_bfs_finds_path():
    algo = GridBFS()
    result = algo.run(SIMPLE_GRID)
    # Should have at least one step with "path" cells or reach the end
    last = result[-1]
    assert last.action == "done"


def test_grid_dfs_returns_steps():
    algo = GridDFS()
    result = algo.run(SIMPLE_GRID)
    assert len(result) > 0


def test_grid_astar_returns_steps():
    algo = GridAStar()
    result = algo.run(SIMPLE_GRID)
    assert len(result) > 0


def test_all_pathfinding_have_meta():
    for cls in [GridBFS, GridDFS, GridAStar]:
        meta = cls().meta()
        assert meta.category == "pathfinding"
        assert meta.id


def test_all_pathfinding_have_default_input():
    for cls in [GridBFS, GridDFS, GridAStar]:
        default = cls().default_input()
        assert "rows" in default
        assert "cols" in default
