"""Tests for the Stag Hunt payoffs (both the standalone table and the preset)."""

import pytest

from snp_core.games.stag_hunt import HARE, STAG, StagHuntGame, stag_hunt
from snp_core.protocols import Action

C, D = Action.COOPERATE, Action.DEFECT


class TestStagHuntGame:
    """The verbatim two-arm table used by the repeated-games notebook."""

    def test_all_joint_actions(self):
        g = StagHuntGame()
        assert g.get_payoffs(STAG, STAG) == (5, 5)
        assert g.get_payoffs(STAG, HARE) == (0, 3)
        assert g.get_payoffs(HARE, STAG) == (3, 0)
        assert g.get_payoffs(HARE, HARE) == (1, 1)


class TestStagHuntPreset:
    """The MatrixGame preset on the shared Action vocabulary."""

    def test_mapping_stag_is_cooperate(self):
        g = stag_hunt()
        assert g.payoffs(C, C) == (5, 5)
        assert g.payoffs(C, D) == (0, 3)
        assert g.payoffs(D, C) == (3, 0)
        assert g.payoffs(D, D) == (1, 1)

    def test_matches_standalone_table(self):
        preset, table = stag_hunt(), StagHuntGame()
        mapping = {C: STAG, D: HARE}
        for a in (C, D):
            for b in (C, D):
                assert preset.payoffs(a, b) == table.get_payoffs(mapping[a], mapping[b])

    def test_rejects_bad_ordering(self):
        with pytest.raises(ValueError):
            stag_hunt(stag=1, hare=5, sucker=0, temptation=3)
