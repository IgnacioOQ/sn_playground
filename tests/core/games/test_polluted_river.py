"""Tests for the sequential Polluted-River MDP."""

import numpy as np
import pytest

from snp_core.games.sequential import PollutedRiverEnv


@pytest.fixture
def env():
    np.random.seed(0)
    e = PollutedRiverEnv(map_size=20, window_size=5, n_agents=2, max_steps=10)
    e.reset()
    return e


def test_state_dim_and_obs_shape(env):
    assert env.state_dim == (5 * 2 + 1) * 2 + 2  # 24
    obs = env.reset()
    assert obs.shape == (2, env.state_dim)


def test_eat_gives_reward_and_adds_pollution(env):
    obs, rewards, done, cleaned = env.step([2, 2])  # both Eat
    assert rewards == [1.0, 1.0]  # apples present at both starting cells
    assert env.pollution == pytest.approx(2 * 0.05 - 0.025)  # two eats, one natural decay
    assert cleaned == [0, 0]
    assert done is False


def test_clean_costs_and_reduces_pollution(env):
    env.step([2, 2])          # raise pollution
    p_before = env.pollution
    _, rewards, _, cleaned = env.step([3, 0])  # agent 0 cleans, agent 1 moves
    assert rewards[0] == pytest.approx(-0.05)
    assert cleaned == [1, 0]
    assert env.pollution < p_before
    assert env.someone_cleaned_last_turn == 1.0


def test_episode_terminates_at_max_steps(env):
    done = False
    for _ in range(10):
        assert done is False
        _, _, done, _ = env.step([0, 1])
    assert done is True


def test_move_actions_clamp_at_edges(env):
    for _ in range(5):
        env.step([0, 1])  # agent 0 left, agent 1 right
    assert env.agents[0] == 0
    assert env.agents[1] == env.map_size - 1
