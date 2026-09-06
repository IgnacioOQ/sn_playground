"""Agent strategies.

- ``snp_core.agents.fixed`` — memoryless / history-based strategies that
  implement the :class:`~snp_core.protocols.Agent` protocol
  (``select_action(observation)`` / ``observe(transition)`` / ``reset()``).
- ``snp_core.agents.bandit`` — tabular learners (UCB, decaying epsilon-greedy,
  contextual bandit). Kept with their native research interface
  (``select_action()`` / ``update(action, reward)`` and, for the contextual
  bandit, ``choice(context)`` / ``update(context, arm, reward)``); the batch
  notebooks drive them directly.
- ``snp_core.agents.deep`` — ensemble / DQN agents. Only importable with the
  optional ``deep`` extra installed (torch). Native
  ``get_action(state)`` / ``update()`` interface.
"""

from snp_core.agents.fixed import (
    AlwaysCooperateAgent,
    AlwaysDefectAgent,
    BaseAgent,
    RandomAgent,
    TitForTatAgent,
)
from snp_core.agents.registry import AGENT_REGISTRY, make_agent

__all__ = [
    "BaseAgent",
    "TitForTatAgent",
    "AlwaysCooperateAgent",
    "AlwaysDefectAgent",
    "RandomAgent",
    "AGENT_REGISTRY",
    "make_agent",
]
