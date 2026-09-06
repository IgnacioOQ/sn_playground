"""Prisoner's Dilemma environment for the web app.

Thin adapter over ``snp_core.games``: keeps the class names and method
signatures the rest of the backend already depends on, while the payoff logic
and constraint checks live in core.
"""

from dataclasses import dataclass
from typing import Tuple

from snp_core.games import prisoners_dilemma
from snp_core.protocols import Action

__all__ = ["Action", "PayoffMatrix", "PrisonersDilemmaEnvironment"]


@dataclass
class PayoffMatrix:
    """Classic Prisoner's Dilemma payoff values (T > R > P > S, 2R > T + S)."""

    temptation: int = 5
    reward: int = 3
    punishment: int = 1
    sucker: int = 0

    def __post_init__(self):
        # Delegates constraint validation to the core factory.
        prisoners_dilemma(
            temptation=self.temptation,
            reward=self.reward,
            punishment=self.punishment,
            sucker=self.sucker,
        )


class PrisonersDilemmaEnvironment:
    """Calculates payoffs for the iterated Prisoner's Dilemma."""

    def __init__(self, payoff_matrix: PayoffMatrix = None):
        self.payoff_matrix = payoff_matrix or PayoffMatrix()
        self._game = prisoners_dilemma(
            temptation=self.payoff_matrix.temptation,
            reward=self.payoff_matrix.reward,
            punishment=self.payoff_matrix.punishment,
            sucker=self.payoff_matrix.sucker,
        )

    def calculate_payoffs(self, action1: Action, action2: Action) -> Tuple[int, int]:
        p1, p2 = self._game.payoffs(action1, action2)
        return int(p1), int(p2)

    def get_payoff_description(self) -> dict:
        desc = self._game.get_payoff_description()
        return {
            "mutual_cooperation": tuple(int(v) for v in desc["mutual_cooperation"]),
            "mutual_defection": tuple(int(v) for v in desc["mutual_defection"]),
            "temptation_vs_sucker": tuple(int(v) for v in desc["temptation_vs_sucker"]),
            "labels": {k: int(v) for k, v in desc["labels"].items()},
        }
