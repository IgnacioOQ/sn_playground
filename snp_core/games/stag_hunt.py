"""Stag Hunt payoffs.

Two forms are provided:

- :class:`StagHuntGame` plus the module-level integer constants — the
  standalone two-arm table used by ``stag_hunt_egreedy_vs_ucb.ipynb``. Kept
  verbatim so that notebook only changes its import path.
- :func:`stag_hunt` — a :class:`~snp_core.games.matrix.MatrixGame` preset on the
  shared ``Action`` vocabulary (Stag = COOPERATE, Hare = DEFECT).
"""

from __future__ import annotations

from snp_core.games.matrix import MatrixGame
from snp_core.protocols import Action

STAG_PAYOFF = 5       # High reward (Cooperation)
HARE_PAYOFF = 1       # Safe reward (Defection)
SUCKER_PAYOFF = 0     # Penalty if you hunt Stag alone
TEMPTATION_PAYOFF = 3 # Reward if you hunt Hare while other hunts Stag

STAG = 0
HARE = 1
ACTIONS = [STAG, HARE]
ACTION_NAMES = ["Stag", "Hare"]


class StagHuntGame:
    def get_payoffs(self, action_a, action_b):
        """
        Returns (payoff_a, payoff_b)
        Matrix:
                    B:Stag    B:Hare
        A:Stag      (5,5)     (0,3)
        A:Hare      (3,0)     (1,1)
        """
        if action_a == STAG and action_b == STAG:
            return STAG_PAYOFF, STAG_PAYOFF
        elif action_a == STAG and action_b == HARE:
            return SUCKER_PAYOFF, TEMPTATION_PAYOFF
        elif action_a == HARE and action_b == STAG:
            return TEMPTATION_PAYOFF, SUCKER_PAYOFF
        else:  # HARE, HARE
            return HARE_PAYOFF, HARE_PAYOFF


def stag_hunt(
    stag: float = STAG_PAYOFF,
    hare: float = HARE_PAYOFF,
    sucker: float = SUCKER_PAYOFF,
    temptation: float = TEMPTATION_PAYOFF,
) -> MatrixGame:
    """Stag Hunt as a :class:`MatrixGame`. Stag = COOPERATE, Hare = DEFECT."""
    if not stag > temptation >= hare > sucker:
        raise ValueError("Must satisfy stag > temptation >= hare > sucker")
    _C, _D = Action.COOPERATE, Action.DEFECT
    return MatrixGame(
        {
            (_C, _C): stag,
            (_C, _D): sucker,
            (_D, _C): temptation,
            (_D, _D): hare,
        },
        name="StagHunt",
    )
