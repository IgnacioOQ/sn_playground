"""Agent strategies for the web app.

Re-exported from ``snp_core.agents``. Add web-app-only strategies here as
subclasses; keep shared ones in core.
"""

from snp_core.agents import (
    AGENT_REGISTRY,
    AlwaysCooperateAgent,
    AlwaysDefectAgent,
    BaseAgent,
    RandomAgent,
    TitForTatAgent,
    make_agent,
)

__all__ = [
    "BaseAgent",
    "TitForTatAgent",
    "AlwaysCooperateAgent",
    "AlwaysDefectAgent",
    "RandomAgent",
    "AGENT_REGISTRY",
    "make_agent",
]
