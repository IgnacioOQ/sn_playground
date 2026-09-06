"""Fixed Prisoner's Dilemma strategies.

These implement the :class:`~snp_core.protocols.Agent` protocol. After each
round the harness calls :meth:`BaseAgent.observe` with a
:class:`~snp_core.protocols.Transition`; fixed strategies only look at
``transition.opponent_action``.
"""

from __future__ import annotations

import random
from abc import ABC, abstractmethod

from snp_core.protocols import Action, Observation, Transition


class BaseAgent(ABC):
    """Abstract base class for matrix-game agents."""

    def __init__(self, name: str = "Agent"):
        self.name = name
        self.history: list[Action] = []           # this agent's own actions
        self.opponent_history: list[Action] = []  # the opponent's actions

    @abstractmethod
    def select_action(self, observation: Observation | None = None) -> Action:
        """Choose an action for the current round."""

    def observe(self, transition: Transition) -> None:
        """Update internal state after a round resolves."""
        self.history.append(transition.own_action)
        self.opponent_history.append(transition.opponent_action)

    def reset(self) -> None:
        """Clear all per-game state."""
        self.history = []
        self.opponent_history = []

    def get_info(self) -> dict:
        """Agent summary for API responses."""
        return {
            "name": self.name,
            "strategy": type(self).__name__,
            "rounds_played": len(self.history),
        }


class TitForTatAgent(BaseAgent):
    """Cooperate first, then mirror the opponent's last action."""

    def __init__(self, name: str = "TitForTat"):
        super().__init__(name=name)

    def select_action(self, observation: Observation | None = None) -> Action:
        if not self.opponent_history:
            return Action.COOPERATE
        return self.opponent_history[-1]


class AlwaysCooperateAgent(BaseAgent):
    """Always cooperate."""

    def __init__(self, name: str = "AlwaysCooperate"):
        super().__init__(name=name)

    def select_action(self, observation: Observation | None = None) -> Action:
        return Action.COOPERATE


class AlwaysDefectAgent(BaseAgent):
    """Always defect."""

    def __init__(self, name: str = "AlwaysDefect"):
        super().__init__(name=name)

    def select_action(self, observation: Observation | None = None) -> Action:
        return Action.DEFECT


class RandomAgent(BaseAgent):
    """Cooperate or defect uniformly at random."""

    def __init__(self, name: str = "Random", seed: int | None = None):
        super().__init__(name=name)
        self._rng = random.Random(seed)

    def select_action(self, observation: Observation | None = None) -> Action:
        return self._rng.choice([Action.COOPERATE, Action.DEFECT])
