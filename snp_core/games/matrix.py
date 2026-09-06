"""Generic 2-player symmetric matrix games and the classic 2x2 presets."""

from __future__ import annotations

from snp_core.protocols import Action

# A symmetric game is stored as the row player's payoff for each ordered
# (own_action, opponent_action) pair.
RowPayoffs = dict[tuple[Action, Action], float]

_C = Action.COOPERATE
_D = Action.DEFECT


class MatrixGame:
    """A 2-player symmetric matrix game.

    Parameters
    ----------
    row_payoffs:
        ``{(own_action, opponent_action): own_payoff}`` for all four action
        pairs. The game is symmetric: player B's payoff for ``(a, b)`` is the
        row payoff for ``(b, a)``.
    """

    def __init__(self, row_payoffs: RowPayoffs, *, name: str = "MatrixGame"):
        missing = {(a, b) for a in (_C, _D) for b in (_C, _D)} - set(row_payoffs)
        if missing:
            raise ValueError(f"row_payoffs is missing entries for {sorted(map(str, missing))}")
        self.name = name
        self._row: RowPayoffs = {(Action(a), Action(b)): float(v) for (a, b), v in row_payoffs.items()}

    def payoffs(self, action_a: Action, action_b: Action) -> tuple[float, float]:
        """Return ``(payoff_a, payoff_b)`` for the joint action."""
        a, b = Action(action_a), Action(action_b)
        return self._row[(a, b)], self._row[(b, a)]

    # Backwards-compatible alias for the web app's environment API.
    calculate_payoffs = payoffs

    def get_payoff_description(self) -> dict:
        """Payoff summary for API responses / UI rendering (T/R/P/S labels)."""
        return {
            "mutual_cooperation": (self._row[(_C, _C)], self._row[(_C, _C)]),
            "mutual_defection": (self._row[(_D, _D)], self._row[(_D, _D)]),
            "temptation_vs_sucker": (self._row[(_D, _C)], self._row[(_C, _D)]),
            "labels": {
                "T": self._row[(_D, _C)],
                "R": self._row[(_C, _C)],
                "P": self._row[(_D, _D)],
                "S": self._row[(_C, _D)],
            },
        }


def prisoners_dilemma(
    temptation: float = 5,
    reward: float = 3,
    punishment: float = 1,
    sucker: float = 0,
    *,
    validate: bool = True,
) -> MatrixGame:
    """Classic Prisoner's Dilemma. COOPERATE/DEFECT map to C/D directly.

    With ``validate`` (default), enforces ``T > R > P > S`` and ``2R > T + S``.
    """
    if validate:
        if not temptation > reward > punishment > sucker:
            raise ValueError("Must satisfy T > R > P > S")
        if not 2 * reward > temptation + sucker:
            raise ValueError("Must satisfy 2R > T + S")
    return MatrixGame(
        {
            (_C, _C): reward,
            (_C, _D): sucker,
            (_D, _C): temptation,
            (_D, _D): punishment,
        },
        name="PrisonersDilemma",
    )


def hawk_dove(
    win: float = 5,
    share: float = 3,
    bluff: float = 1,
    fight: float = 0,
) -> MatrixGame:
    """Hawk-Dove / Chicken: anti-coordination, ``T > R > S > P``.

    DEFECT is Hawk, COOPERATE is Dove.
    """
    if not win > share > bluff > fight:
        raise ValueError("Must satisfy win > share > bluff > fight (T > R > S > P)")
    return MatrixGame(
        {
            (_C, _C): share,
            (_C, _D): bluff,
            (_D, _C): win,
            (_D, _D): fight,
        },
        name="HawkDove",
    )
