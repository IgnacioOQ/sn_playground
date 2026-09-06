"""Shared vocabulary and structural interfaces for games and agents.

Two tiers of agent live in the playground:

- **Matrix-game agents** (``snp_core.agents.fixed`` and the tabular learners in
  ``snp_core.agents.bandit``) speak the :class:`Agent` protocol below:
  ``select_action(observation) -> Action`` / ``observe(transition)`` / ``reset()``.
  This is the interface the web app and any simple round-based harness drives.
- **Deep RL agents** (``snp_core.agents.deep``) keep their native
  ``get_action(state) -> (action, std)`` / ``update()`` interface with an
  explicit replay buffer. They operate on high-dimensional observations and
  integer action spaces, so they do not implement :class:`Agent`; the batch
  notebooks drive them directly.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Protocol, runtime_checkable


class Action(str, Enum):
    """The two moves in a cooperation game.

    ``str``-valued so it serialises straight to JSON and compares equal to the
    wire strings ``"cooperate"`` / ``"defect"`` used by the web API.
    """

    COOPERATE = "cooperate"
    DEFECT = "defect"

    def __str__(self) -> str:  # pragma: no cover - cosmetic
        return self.value


@dataclass(frozen=True)
class Observation:
    """What a matrix-game agent sees before choosing an action.

    Every field is optional; a memoryless agent ignores all of them. ``context``
    carries a discrete label (opponent id, group flag, ...) for contextual /
    anonymity studies.
    """

    round_index: int = 0
    own_history: tuple[Action, ...] = field(default_factory=tuple)
    opponent_history: tuple[Action, ...] = field(default_factory=tuple)
    context: Any = None


@dataclass(frozen=True)
class Transition:
    """The outcome of a single round, handed to every agent after it resolves.

    Fixed strategies read ``opponent_action``; bandit learners read ``reward``
    (an alias for ``own_payoff``).
    """

    own_action: Action
    opponent_action: Action
    own_payoff: float
    opponent_payoff: float
    round_index: int = 0
    context: Any = None

    @property
    def reward(self) -> float:
        return self.own_payoff


@runtime_checkable
class MatrixGame(Protocol):
    """A 2-player game that maps a joint action to a pair of payoffs."""

    def payoffs(self, action_a: Action, action_b: Action) -> tuple[float, float]: ...


@runtime_checkable
class Agent(Protocol):
    """A round-based matrix-game strategy."""

    name: str

    def select_action(self, observation: Observation | None = None) -> Action: ...

    def observe(self, transition: Transition) -> None: ...

    def reset(self) -> None: ...
