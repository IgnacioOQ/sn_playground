"""Tests for the game registry."""

import pytest

from snp_core.games import make_game
from snp_core.games.registry import GAME_REGISTRY
from snp_core.protocols import Action, MatrixGame

C, D = Action.COOPERATE, Action.DEFECT


def test_registry_keys():
    assert set(GAME_REGISTRY) == {"prisoners_dilemma", "stag_hunt", "hawk_dove"}


@pytest.mark.parametrize("name", sorted(GAME_REGISTRY))
def test_make_game_returns_matrix_game(name):
    assert isinstance(make_game(name), MatrixGame)


def test_make_game_passes_kwargs():
    g = make_game("prisoners_dilemma", temptation=10, reward=6, punishment=1, sucker=0)
    assert g.payoffs(D, C) == (10, 0)


def test_make_game_unknown():
    with pytest.raises(KeyError, match="unknown game"):
        make_game("ultimatum")
