"""Game definitions: payoff structures over joint actions.

- :class:`~snp_core.games.matrix.MatrixGame` — a generic 2-player symmetric
  matrix game.
- Presets: :func:`~snp_core.games.matrix.prisoners_dilemma`,
  :func:`~snp_core.games.stag_hunt.stag_hunt`,
  :func:`~snp_core.games.matrix.hawk_dove`.
- :class:`~snp_core.games.stag_hunt.StagHuntGame` — the standalone two-arm
  payoff table used by the repeated-games notebook.
- :class:`~snp_core.games.bandit_env.BanditEnvironment` — the contextual-bandit
  wrapper used by the Q-value initialisation study.
- :class:`~snp_core.games.sequential.polluted_river.PollutedRiverEnv` — the
  sequential public-goods MDP.
"""

from snp_core.games.matrix import MatrixGame, hawk_dove, prisoners_dilemma
from snp_core.games.registry import GAME_REGISTRY, make_game
from snp_core.games.stag_hunt import StagHuntGame, stag_hunt

__all__ = [
    "MatrixGame",
    "prisoners_dilemma",
    "stag_hunt",
    "hawk_dove",
    "StagHuntGame",
    "GAME_REGISTRY",
    "make_game",
]
