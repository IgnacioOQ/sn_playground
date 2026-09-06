"""HTTP-level tests for the web PD app. Requires fastapi + httpx."""

import pytest

pytest.importorskip("fastapi", reason="requires the 'web' extra")
pytest.importorskip("httpx", reason="requires the 'dev' extra (httpx)")

from fastapi.testclient import TestClient  # noqa: E402


@pytest.fixture
def client(tmp_path, monkeypatch):
    import backend.logging as logmod
    from backend.api.main import app
    from backend.api.session import clear_all_sessions

    monkeypatch.setattr(logmod, "DATA_DIR", tmp_path)
    clear_all_sessions()
    return TestClient(app)


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_init_returns_first_agent_action(client):
    r = client.post("/simulation/init", json={"num_rounds": 5, "agent_type": "tit_for_tat"})
    assert r.status_code == 200
    body = r.json()
    assert body["session_id"]
    state = body["state"]
    assert state["agent_action"] == "cooperate"  # TitForTat opens with cooperation
    assert state["total_rounds"] == 5
    assert state["game_over"] is False


def test_full_game_drives_to_completion(client):
    session_id = client.post("/simulation/init", json={"num_rounds": 3}).json()["session_id"]
    last = None
    for _ in range(3):
        r = client.post("/simulation/step", json={"session_id": session_id, "action": "cooperate"})
        assert r.status_code == 200
        last = r.json()["state"]
    assert last["game_over"] is True
    assert last["current_round"] == 3
    assert len(last["history"]) == 3


def test_step_after_game_over_is_rejected(client):
    session_id = client.post("/simulation/init", json={"num_rounds": 1}).json()["session_id"]
    client.post("/simulation/step", json={"session_id": session_id, "action": "defect"})
    r = client.post("/simulation/step", json={"session_id": session_id, "action": "defect"})
    assert r.status_code == 400


def test_unknown_session_is_404(client):
    r = client.post("/simulation/step", json={"session_id": "nope", "action": "cooperate"})
    assert r.status_code == 404


def test_state_endpoint_round_trips(client):
    session_id = client.post("/simulation/init", json={"num_rounds": 4}).json()["session_id"]
    client.post("/simulation/step", json={"session_id": session_id, "action": "defect"})
    state = client.get(f"/simulation/state/{session_id}").json()
    assert state["current_round"] == 1
    assert state["history"][0]["human_action"] == "defect"
