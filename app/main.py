from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app import registry
from app.models import RunRequest, RunResponse

app = FastAPI(title="AlgoViz API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/algorithms")
def list_algorithms():
    return [a.meta().model_dump() for a in registry.get_all()]


@app.get("/api/algorithms/{algorithm_id}")
def get_algorithm(algorithm_id: str):
    algo = registry.get_by_id(algorithm_id)
    if algo is None:
        raise HTTPException(status_code=404, detail="Algorithm not found")
    return algo.meta().model_dump()


@app.post("/api/algorithms/{algorithm_id}/run")
def run_algorithm(algorithm_id: str, body: RunRequest):
    algo = registry.get_by_id(algorithm_id)
    if algo is None:
        raise HTTPException(status_code=404, detail="Algorithm not found")
    steps = algo.run(body.input)
    return RunResponse(
        algorithm=algorithm_id,
        steps=steps,
        total_steps=len(steps),
    ).model_dump()


@app.get("/api/algorithms/{algorithm_id}/default-input")
def default_input(algorithm_id: str):
    algo = registry.get_by_id(algorithm_id)
    if algo is None:
        raise HTTPException(status_code=404, detail="Algorithm not found")
    return {"input": algo.default_input()}
