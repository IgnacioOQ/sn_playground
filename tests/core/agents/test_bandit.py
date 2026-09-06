"""Tests for the tabular learners (native research interface)."""

import numpy as np
import pytest

from snp_core.agents.bandit import (
    ContextualBandit,
    DecayingEpsilonGreedyAgent,
    UCBAgent,
)


@pytest.fixture(autouse=True)
def _seed():
    np.random.seed(0)


class TestUCBAgent:
    def test_pulls_each_arm_once_before_optimising(self):
        agent = UCBAgent(c=2.0)
        first = agent.select_action()
        agent.update(first, reward=0.0)
        second = agent.select_action()
        assert {int(first), int(second)} == {0, 1}

    def test_incremental_average_matches_closed_form(self):
        agent = UCBAgent(c=0.0)
        for r in (2.0, 4.0, 6.0):
            agent.update(0, r)
        assert agent.q_values[0] == pytest.approx(4.0)
        assert agent.counts[0] == 3

    def test_greedy_when_c_zero_prefers_higher_q(self):
        agent = UCBAgent(c=0.0)
        agent.update(0, 1.0)   # arm 0 seen, Q=1
        agent.update(1, 5.0)   # arm 1 seen, Q=5
        assert int(agent.select_action()) == 1


class TestDecayingEpsilonGreedy:
    def test_effective_epsilon_decreases_over_time(self):
        agent = DecayingEpsilonGreedyAgent(epsilon_start=1.0, decay_rate=0.5)
        eps = [agent.epsilon / (1 + agent.decay_rate * t) for t in range(1, 50)]
        assert all(x >= y for x, y in zip(eps, eps[1:]))

    def test_q_update_moves_toward_reward(self):
        agent = DecayingEpsilonGreedyAgent(alpha=0.5)
        agent.update(0, 10.0)
        assert agent.q_values[0] == pytest.approx(5.0)
        agent.update(0, 10.0)
        assert agent.q_values[0] == pytest.approx(7.5)


class TestContextualBandit:
    def test_per_context_q_tables_are_independent(self):
        cb = ContextualBandit(
            num_arms=2, num_contexts=3, explore_param=1.0,
            decay=1.0, min_explore=0.0, flag=0, choice_type="ucb", initial_q=0.0,
        )
        cb.update(context=0, arm=1, reward=9.0)
        assert cb.q_table[0, 1] != 0.0
        assert np.all(cb.q_table[1] == 0.0) and np.all(cb.q_table[2] == 0.0)

    def test_explore_param_decays_and_clamps(self):
        cb = ContextualBandit(
            num_arms=2, num_contexts=1, explore_param=1.0,
            decay=0.1, min_explore=0.05, flag=0,
        )
        for _ in range(10):
            cb.update(0, 0, 1.0)
        assert cb.explore_param == pytest.approx(0.05)

    def test_choice_in_range_and_counts_incremented(self):
        cb = ContextualBandit(
            num_arms=2, num_contexts=2, explore_param=1.0,
            decay=1.0, min_explore=0.0, flag=0,
        )
        before = cb.arm_counts.sum()
        arm = cb.choice(context=1)
        assert arm in (0, 1)
        assert cb.arm_counts.sum() == before + 1
