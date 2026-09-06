"""Tests for MatrixGame and the 2x2 presets."""

import pytest

from snp_core.games.matrix import MatrixGame, hawk_dove, prisoners_dilemma
from snp_core.protocols import Action

C, D = Action.COOPERATE, Action.DEFECT


class TestMatrixGame:
    def test_rejects_incomplete_table(self):
        with pytest.raises(ValueError, match="missing entries"):
            MatrixGame({(C, C): 3, (D, D): 1})

    def test_symmetric_payoffs(self):
        g = MatrixGame({(C, C): 3, (C, D): 0, (D, C): 5, (D, D): 1})
        assert g.payoffs(C, D) == (0, 5)
        assert g.payoffs(D, C) == (5, 0)
        assert g.payoffs(C, C) == (3, 3)
        assert g.payoffs(D, D) == (1, 1)

    def test_accepts_wire_strings(self):
        g = prisoners_dilemma()
        assert g.payoffs("defect", "cooperate") == (5, 0)

    def test_calculate_payoffs_alias(self):
        g = prisoners_dilemma()
        assert g.calculate_payoffs(C, C) == g.payoffs(C, C)


class TestPrisonersDilemma:
    def test_default_payoffs(self):
        g = prisoners_dilemma()
        assert g.payoffs(C, C) == (3, 3)
        assert g.payoffs(D, D) == (1, 1)
        assert g.payoffs(D, C) == (5, 0)
        assert g.payoffs(C, D) == (0, 5)

    def test_constraint_t_r_p_s(self):
        with pytest.raises(ValueError, match="T > R > P > S"):
            prisoners_dilemma(temptation=2, reward=3, punishment=1, sucker=0)

    def test_constraint_2r_gt_t_plus_s(self):
        with pytest.raises(ValueError, match=r"2R > T \+ S"):
            prisoners_dilemma(temptation=5, reward=2, punishment=1, sucker=0)

    def test_validate_can_be_disabled(self):
        g = prisoners_dilemma(temptation=1, reward=1, punishment=1, sucker=1, validate=False)
        assert g.payoffs(C, C) == (1, 1)

    def test_payoff_description_labels(self):
        desc = prisoners_dilemma().get_payoff_description()
        assert desc["labels"] == {"T": 5, "R": 3, "P": 1, "S": 0}
        assert desc["mutual_cooperation"] == (3, 3)
        assert desc["temptation_vs_sucker"] == (5, 0)


class TestHawkDove:
    def test_anti_coordination_ordering(self):
        g = hawk_dove()
        # T > R > S > P
        assert g.payoffs(D, C)[0] > g.payoffs(C, C)[0] > g.payoffs(C, D)[0] > g.payoffs(D, D)[0]

    def test_rejects_bad_ordering(self):
        with pytest.raises(ValueError):
            hawk_dove(win=1, share=2, bluff=3, fight=4)
