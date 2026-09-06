"""Name -> agent factory lookup for the fixed matrix-game strategies.

Only the protocol-compliant fixed strategies are registered here (this is what
the web app selects between). The tabular and deep learners have bespoke
constructors and are instantiated directly by their notebooks.
"""

from __future__ import annotations

from snp_core.agents.fixed import (
    AlwaysCooperateAgent,
    AlwaysDefectAgent,
    BaseAgent,
    RandomAgent,
    TitForTatAgent,
)

AGENT_REGISTRY = {
    "tit_for_tat": TitForTatAgent,
    "always_cooperate": AlwaysCooperateAgent,
    "always_defect": AlwaysDefectAgent,
    "random": RandomAgent,
}


def make_agent(agent_type: str, **kwargs) -> BaseAgent:
    """Build a fixed-strategy agent by name."""
    try:
        cls = AGENT_REGISTRY[agent_type]
    except KeyError:
        raise KeyError(
            f"unknown agent_type {agent_type!r}; available: {sorted(AGENT_REGISTRY)}"
        ) from None
    return cls(**kwargs)
