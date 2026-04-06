# Algorithm Visualizer - Backend

FastAPI backend that executes algorithms step-by-step and returns snapshots for visualization. Built for coding interview preparation.

## Algorithms Supported

| Category | Algorithms |
|----------|-----------|
| Sorting | Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort |
| Graph | BFS, DFS, Dijkstra, A* |
| Tree | BST Insert, BST Search, Inorder/Preorder/Postorder Traversal |
| Pathfinding | Grid BFS, Grid DFS, Grid A* |

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/api/algorithms` | List all algorithms with metadata |
| `GET` | `/api/algorithms/{id}` | Get algorithm detail (complexity, description, interview tips) |
| `POST` | `/api/algorithms/{id}/run` | Execute algorithm with input, returns step-by-step snapshots |
| `GET` | `/api/algorithms/{id}/default-input` | Get default input for an algorithm |

### Example

```bash
# Run bubble sort
curl -X POST http://localhost:8000/api/algorithms/bubble-sort/run \
  -H "Content-Type: application/json" \
  -d '{"input": [5, 3, 8, 1, 9, 2]}'
```

Each step in the response includes:
- `description` — human-readable explanation of what's happening
- `state` — full data structure state at this step
- `highlights` — which elements to visually emphasize
- `action` — the type of operation (compare, swap, visit, etc.)

## Tech Stack

- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn

## Getting Started

### Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Run

```bash
uvicorn app.main:app --port 8000
```

API docs available at http://localhost:8000/docs

### Test

```bash
pytest -v
```

## Project Structure

```
app/
├── main.py          # FastAPI app with CORS and route handlers
├── models.py        # Pydantic models (Step, AlgorithmMeta, etc.)
├── registry.py      # Algorithm registry (lookup by id/category)
└── algorithms/
    ├── base.py      # Abstract base class with step-capture interface
    ├── sorting.py   # 5 sorting algorithm implementations
    ├── graph.py     # 4 graph algorithm implementations
    ├── tree.py      # 5 tree algorithm implementations
    └── pathfinding.py  # 3 grid pathfinding implementations
```

## Related

- [Algorithm Visualizer Frontend](https://github.com/Tonipenyallop/algorithm_visualizer_frontend)
