"""Deep RL agents for the Polluted-River MDP and the 1-D uncertainty sandbox.

Requires the optional ``deep`` extra (``pip install -e ".[deep]"``). Importing
this subpackage without ``torch`` raises a clear ImportError.
"""

try:
    import torch as _torch  # noqa: F401
except ImportError as exc:  # pragma: no cover - depends on install extras
    raise ImportError(
        "snp_core.agents.deep requires torch. Install it with: "
        'pip install -e ".[deep]"'
    ) from exc

from snp_core.agents.deep.ensemble_dqn import (
    EnsembleAgent,
    EpsilonGreedyAgent,
    SoftmaxAgent,
)
from snp_core.agents.deep.networks import QNetwork, ReplayBuffer

__all__ = [
    "EnsembleAgent",
    "EpsilonGreedyAgent",
    "SoftmaxAgent",
    "QNetwork",
    "ReplayBuffer",
]
