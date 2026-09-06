"""snp_core — shared primitives for the sn_playground social-norms experiments.

The playground hosts several independent projects under ``projects/``. Anything
they genuinely share lives here:

- ``snp_core.protocols`` — the vocabulary (``Action``, ``Observation``,
  ``Transition``) and the structural interfaces every game and agent codes
  against.
- ``snp_core.games`` — payoff structures: generic matrix games, the classic
  2x2 presets (Prisoner's Dilemma, Stag Hunt, Hawk-Dove) and the sequential
  Polluted-River MDP.
- ``snp_core.agents`` — action-selection strategies: fixed strategies, tabular
  bandit learners, and (behind the optional ``deep`` extra) the ensemble /
  DQN agents.
- ``snp_core.logging`` — a single JSON episode logger used by both the web app
  and the batch experiment harnesses.

``snp_core`` imports cleanly without ``torch``; the deep agents are only
importable when the ``deep`` optional dependency is installed.
"""

from snp_core.protocols import Action, Observation, Transition

__all__ = ["Action", "Observation", "Transition"]
