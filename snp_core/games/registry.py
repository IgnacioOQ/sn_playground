"""Name -> game factory lookup for the matrix-game presets."""

from __future__ import annotations

from snp_core.games.matrix import MatrixGame, hawk_dove, prisoners_dilemma
from snp_core.games.stag_hunt import stag_hunt

GAME_REGISTRY = {
    "prisoners_dilemma": prisoners_dilemma,
    "stag_hunt": stag_hunt,
    "hawk_dove": hawk_dove,
}


def make_game(name: str, **kwargs) -> MatrixGame:
    """Build a matrix game by name, passing ``kwargs`` to its factory."""
    try:
        factory = GAME_REGISTRY[name]
    except KeyError:
        raise KeyError(
            f"unknown game {name!r}; available: {sorted(GAME_REGISTRY)}"
        ) from None
    return factory(**kwargs)
