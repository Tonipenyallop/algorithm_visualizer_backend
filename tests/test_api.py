import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.fixture
def client():
    transport = ASGITransport(app=app)
    return AsyncClient(transport=transport, base_url="http://test")


@pytest.mark.anyio
async def test_list_algorithms(client):
    resp = await client.get("/api/algorithms")
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)
    assert len(data) > 0
    # Check structure of first item
    item = data[0]
    assert "id" in item
    assert "name" in item
    assert "category" in item


@pytest.mark.anyio
async def test_get_algorithm(client):
    resp = await client.get("/api/algorithms/bubble-sort")
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == "bubble-sort"
    assert "complexity" in data
    assert "interview_tips" in data


@pytest.mark.anyio
async def test_get_algorithm_not_found(client):
    resp = await client.get("/api/algorithms/nonexistent")
    assert resp.status_code == 404


@pytest.mark.anyio
async def test_run_algorithm(client):
    resp = await client.post("/api/algorithms/bubble-sort/run", json={"input": [5, 3, 1]})
    assert resp.status_code == 200
    data = resp.json()
    assert data["algorithm"] == "bubble-sort"
    assert len(data["steps"]) > 0
    assert data["total_steps"] == len(data["steps"])


@pytest.mark.anyio
async def test_default_input(client):
    resp = await client.get("/api/algorithms/bubble-sort/default-input")
    assert resp.status_code == 200
    data = resp.json()
    assert "input" in data
