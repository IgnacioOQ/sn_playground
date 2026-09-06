"""Tests for the fixed Prisoner's Dilemma strategies (ported from the web app)."""

import pytest

from snp_core.agents.fixed import (
    AlwaysCooperateAgent,
    AlwaysDefectAgent,
    RandomAgent,
    TitForTatAgent,
)
from snp_core.protocols import Action, Transition

C, D = Action.COOPERATE, Action.DEFECT


def tr(own: Action, opp: Action, i: int = 0) -> Transition:
    """Build a Transition with dummy payoffs (fixed agents ignore them)."""
    return Transition(own_action=own, opponent_action=opp, own_payoff=0, opponent_payoff=0, round_index=i)


class TestTitForTat:
    @pytest.fixture
    def agent(self):
        return TitForTatAgent()

    def test_first_move_cooperates(self, agent):
        assert agent.select_action() == C

    def test_mirrors_cooperation(self, agent):
        a1 = agent.select_action()
        agent.observe(tr(a1, C))
        assert agent.select_action() == C

    def test_mirrors_defection(self, agent):
        a1 = agent.select_action()
        agent.observe(tr(a1, D))
        assert agent.select_action() == D

    def test_forgives_after_cooperation(self, agent):
        agent.observe(tr(C, D))
        a2 = agent.select_action()
        assert a2 == D
        agent.observe(tr(a2, C))
        assert agent.select_action() == C

    def test_full_sequence(self, agent):
        assert agent.select_action() == C
        agent.observe(tr(C, C))
        assert agent.select_action() == C
        agent.observe(tr(C, D))
        assert agent.select_action() == D
        agent.observe(tr(D, D))
        assert agent.select_action() == D
        agent.observe(tr(D, C))
        assert agent.select_action() == C

    def test_reset_clears_history(self, agent):
        agent.observe(tr(C, D))
        agent.reset()
        assert agent.select_action() == C
        assert agent.history == []
        assert agent.opponent_history == []

    def test_implements_agent_protocol(self, agent):
        from snp_core.protocols import Agent

        assert isinstance(agent, Agent)

    def test_get_info(self, agent):
        agent.observe(tr(C, C))
        info = agent.get_info()
        assert info == {"name": "TitForTat", "strategy": "TitForTatAgent", "rounds_played": 1}


class TestAlwaysCooperate:
    def test_always_cooperates(self):
        agent = AlwaysCooperateAgent()
        for _ in range(10):
            assert agent.select_action() == C
            agent.observe(tr(C, D))


class TestAlwaysDefect:
    def test_always_defects(self):
        agent = AlwaysDefectAgent()
        for _ in range(10):
            assert agent.select_action() == D
            agent.observe(tr(D, C))


class TestRandomAgent:
    def test_deterministic_with_seed(self):
        a1, a2 = RandomAgent(seed=42), RandomAgent(seed=42)
        assert [a1.select_action() for _ in range(10)] == [a2.select_action() for _ in range(10)]

    def test_produces_both_actions(self):
        agent = RandomAgent(seed=123)
        actions = [agent.select_action() for _ in range(100)]
        assert C in actions and D in actions
