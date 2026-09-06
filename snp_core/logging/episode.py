"""Persist a completed episode as a single JSON file.

Schema (unchanged from the original web-app logger)::

    {
      "session_id": "...",
      "timestamp": "ISO-8601",
      "metadata": {"agent_name": ..., "agent_type": ..., "num_rounds": ...},
      "config": {...},
      "final_scores": {"human": int, "agent": int},
      "winner": "human" | "agent" | "tie",
      "steps": [
        {"step": 0, "human_action": ..., "agent_action": ...,
         "outcome_human": ..., "outcome_agent": ...,
         "next_step": 1, "done": false},
        ...
      ]
    }
"""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Iterable

# Default output location: <repo-root>/data/sessions. Resolved relative to this
# file (snp_core/logging/episode.py -> repo root is three parents up).
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parents[2] / "data" / "sessions"


def _field(record: Any, name: str) -> Any:
    """Read ``name`` from a mapping or an attribute-bearing object."""
    if isinstance(record, dict):
        return record[name]
    return getattr(record, name)


def _coerce(value: Any) -> Any:
    """Render enums / numpy scalars as plain JSON values."""
    if hasattr(value, "value") and not isinstance(value, (str, int, float)):
        return value.value
    if hasattr(value, "item"):
        return value.item()
    return value


def save_episode(
    episode_id: str,
    *,
    history: Iterable[Any],
    agent_score: float,
    human_score: float,
    agent_name: str,
    agent_type: str,
    config: dict[str, Any],
    output_dir: Path | str | None = None,
) -> str:
    """Write one episode to ``{output_dir}/{episode_id}.json``; return the path.

    ``history`` is an iterable of round records — mappings or objects exposing
    ``agent_action``, ``human_action``, ``agent_payoff``, ``human_payoff``.
    """
    out_dir = Path(output_dir) if output_dir is not None else DEFAULT_OUTPUT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)

    rounds = list(history)
    num_rounds = len(rounds)

    steps = []
    for i, rec in enumerate(rounds):
        steps.append(
            {
                "step": i,
                "human_action": _coerce(_field(rec, "human_action")),
                "agent_action": _coerce(_field(rec, "agent_action")),
                "outcome_human": _coerce(_field(rec, "human_payoff")),
                "outcome_agent": _coerce(_field(rec, "agent_payoff")),
                "next_step": i + 1,
                "done": i == num_rounds - 1,
            }
        )

    winner = (
        "human" if human_score > agent_score
        else "agent" if agent_score > human_score
        else "tie"
    )

    episode = {
        "session_id": episode_id,
        "timestamp": datetime.now().astimezone().isoformat(),
        "metadata": {
            "agent_name": agent_name,
            "agent_type": agent_type,
            "num_rounds": config.get("num_rounds", num_rounds),
        },
        "config": config,
        "final_scores": {"human": human_score, "agent": agent_score},
        "winner": winner,
        "steps": steps,
    }

    filepath = out_dir / f"{episode_id}.json"
    with open(filepath, "w") as f:
        json.dump(episode, f, indent=2)
    return str(filepath)


def load_episode(
    episode_id: str, output_dir: Path | str | None = None
) -> dict[str, Any] | None:
    """Load one episode by id, or ``None`` if it does not exist."""
    out_dir = Path(output_dir) if output_dir is not None else DEFAULT_OUTPUT_DIR
    filepath = out_dir / f"{episode_id}.json"
    if not filepath.exists():
        return None
    with open(filepath) as f:
        return json.load(f)


def list_episodes(output_dir: Path | str | None = None) -> list[str]:
    """List saved episode ids."""
    out_dir = Path(output_dir) if output_dir is not None else DEFAULT_OUTPUT_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    return sorted(f.stem for f in out_dir.glob("*.json"))
