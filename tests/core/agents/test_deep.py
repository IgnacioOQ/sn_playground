"""Tests for the deep RL agents. Skipped unless the ``deep`` extra is installed."""

import numpy as np
import pytest

torch = pytest.importorskip("torch", reason="requires the 'deep' extra")

pytestmark = pytest.mark.deep

from snp_core.agents.deep import (  # noqa: E402
    EnsembleAgent,
    EpsilonGreedyAgent,
    QNetwork,
    ReplayBuffer,
)

STATE_DIM, ACTION_DIM = 24, 4


class TestReplayBuffer:
    def test_push_and_sample_shapes(self):
        buf = ReplayBuffer(capacity=100)
        for _ in range(32):
            buf.push(np.zeros(STATE_DIM), 1, 0.5, np.ones(STATE_DIM), False)
        s, a, r, ns, d = buf.sample(16)
        assert s.shape == (16, STATE_DIM)
        assert a.shape == (16,) and r.shape == (16,)
        assert ns.shape == (16, STATE_DIM) and d.shape == (16,)

    def test_capacity_is_bounded(self):
        buf = ReplayBuffer(capacity=10)
        for i in range(50):
            buf.push(np.zeros(STATE_DIM), 0, 0.0, np.zeros(STATE_DIM), False)
        assert len(buf) == 10


class TestQNetwork:
    def test_forward_output_shape(self):
        net = QNetwork(STATE_DIM, ACTION_DIM, use_rpf=False)
        out = net(torch.zeros(1, STATE_DIM))
        assert out.shape == (1, ACTION_DIM)

    def test_prior_bias_offsets_output(self):
        biased = QNetwork(STATE_DIM, ACTION_DIM, prior_bias=-2.0, use_rpf=False)
        with torch.no_grad():
            out = biased(torch.zeros(1, STATE_DIM))
        assert torch.allclose(out, torch.full((1, ACTION_DIM), -2.0), atol=1e-5)


class TestEnsembleAgent:
    def _agent(self, **kw):
        return EnsembleAgent(
            state_dim=STATE_DIM, action_dim=ACTION_DIM, agent_id=0,
            device="cpu", num_models=3, **kw,
        )

    def test_get_action_returns_valid_action_and_nonneg_std(self):
        agent = self._agent()
        action, std = agent.get_action(np.zeros(STATE_DIM, dtype=np.float32))
        assert 0 <= int(action) < ACTION_DIM
        assert std >= 0.0

    def test_ucb_and_maximax_are_distinguishable(self):
        ucb = self._agent(use_maximax=False)
        mmx = self._agent(use_maximax=True)
        assert ucb.use_maximax is False and mmx.use_maximax is True

    def test_beta_decays_and_clamps(self):
        agent = self._agent(ucb_beta_start=1.0, ucb_beta_min=0.5, ucb_beta_decay=0.1)
        for _ in range(10):
            agent.decay_beta()
        assert agent.beta == pytest.approx(0.5)

    def test_update_is_noop_with_empty_buffer(self):
        agent = self._agent()
        agent.update()  # must not raise


class TestEpsilonGreedyAgent:
    def test_epsilon_decays_and_clamps(self):
        agent = EpsilonGreedyAgent(
            state_dim=STATE_DIM, action_dim=ACTION_DIM, agent_id=0, device="cpu",
            epsilon_start=1.0, epsilon_min=0.1, epsilon_decay=0.5,
        )
        for _ in range(20):
            agent.decay_epsilon()
        assert agent.epsilon == pytest.approx(0.1)
