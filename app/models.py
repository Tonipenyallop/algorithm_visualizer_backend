from __future__ import annotations

from pydantic import BaseModel


class Highlight(BaseModel):
    indices: list[int]
    color: str  # "primary" | "secondary" | "success" | "danger"
    label: str | None = None


class Step(BaseModel):
    index: int
    description: str
    state: dict  # AlgorithmState varies by category
    highlights: list[Highlight]
    action: str


class Complexity(BaseModel):
    time: dict[str, str]  # {"best": "O(n)", "average": "O(n^2)", "worst": "O(n^2)"}
    space: str


class AlgorithmMeta(BaseModel):
    id: str
    name: str
    category: str  # "sorting" | "graph" | "tree" | "pathfinding"
    complexity: Complexity
    description: str
    interview_tips: list[str]


class RunRequest(BaseModel):
    input: list | dict


class RunResponse(BaseModel):
    algorithm: str
    steps: list[Step]
    total_steps: int
