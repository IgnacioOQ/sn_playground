"""Tests for the shared JSON episode logger."""

import json
from dataclasses import dataclass

import pytest

from snp_core.logging import list_episodes, load_episode, save_episode
from snp_core.protocols import Action


@dataclass
class Round:
    agent_action: Action
    human_action: Action
    agent_payoff: int
    human_payoff: int


@pytest.fixture
def history():
    return [
        Round(Action.COOPERATE, Action.COOPERATE, 3, 3),
        Round(Action.DEFECT, Action.COOPERATE, 5, 0),
    ]


def _save(tmp_path, history, **overrides):
    kwargs = dict(
        episode_id="ep-1",
        history=history,
        agent_score=8,
        human_score=3,
        agent_name="TitForTat",
        agent_type="tit_for_tat",
        config={"num_rounds": 2, "agent_type": "tit_for_tat"},
        output_dir=tmp_path,
    )
    kwargs.update(overrides)
    return save_episode(**kwargs)


def test_writes_file_with_expected_schema(tmp_path, history):
    path = _save(tmp_path, history)
    data = json.loads(open(path).read())

    assert data["session_id"] == "ep-1"
    assert data["final_scores"] == {"human": 3, "agent": 8}
    assert data["winner"] == "agent"
    assert data["metadata"]["num_rounds"] == 2
    assert "timestamp" in data

    assert [s["step"] for s in data["steps"]] == [0, 1]
    assert data["steps"][0] == {
        "step": 0, "human_action": "cooperate", "agent_action": "cooperate",
        "outcome_human": 3, "outcome_agent": 3, "next_step": 1, "done": False,
    }
    assert data["steps"][-1]["done"] is True


def test_enums_serialised_as_plain_strings(tmp_path, history):
    data = json.loads(open(_save(tmp_path, history)).read())
    assert all(isinstance(s["agent_action"], str) for s in data["steps"])


def test_creates_missing_output_dir(tmp_path, history):
    nested = tmp_path / "a" / "b" / "sessions"
    _save(tmp_path, history, output_dir=nested)
    assert (nested / "ep-1.json").exists()


def test_round_trip_and_listing(tmp_path, history):
    _save(tmp_path, history, episode_id="ep-x")
    _save(tmp_path, history, episode_id="ep-y")
    assert list_episodes(tmp_path) == ["ep-x", "ep-y"]
    assert load_episode("ep-x", tmp_path)["session_id"] == "ep-x"
    assert load_episode("missing", tmp_path) is None


def test_tie_and_human_winner(tmp_path, history):
    assert json.loads(open(_save(tmp_path, history, agent_score=5, human_score=5)).read())["winner"] == "tie"
    assert json.loads(open(_save(tmp_path, history, agent_score=1, human_score=9)).read())["winner"] == "human"


def test_accepts_mapping_rounds(tmp_path):
    rounds = [
        {"agent_action": "cooperate", "human_action": "defect", "agent_payoff": 0, "human_payoff": 5},
    ]
    data = json.loads(open(_save(tmp_path, rounds)).read())
    assert data["steps"][0]["outcome_agent"] == 0
