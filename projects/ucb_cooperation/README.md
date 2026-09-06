# ucb_cooperation

Research strands for an in-progress paper on **how the representation of
uncertainty in an agent's beliefs determines whether cooperation emerges in
social dilemmas**.

Headline result: learning agents that reason with **upper confidence bounds
(UCB)** over their action-value estimates cooperate in the iterated Prisoner's
Dilemma, the Stag Hunt, and a sequential public-goods task, while
otherwise-identical agents using ε-greedy or softmax exploration converge to
mutual defection.

The classical impossibility result assumes **point-estimate beliefs and
deterministic payoffs**. Relaxing the point-estimate assumption — to credal
sets, frequentist interval estimates, or learned predictive distributions — and
pairing it with a decision rule sensitive to that interval changes the picture.

## Strands

| # | Folder | Core question |
|---|---|---|
| 1 | [`01_imprecise_probabilities/`](01_imprecise_probabilities/) | How does the initial Q-estimate determine whether a UCB learner finds the cooperative equilibrium in the iterated PD? |
| 2 | [`02_repeated_games_ucb/`](02_repeated_games_ucb/) | In one-shot-payoff repeated games, why does deterministic optimism (UCB) sustain cooperation where stochastic exploration does not? |
| 3 | [`03_sequential_games_ucb/`](03_sequential_games_ucb/) | Does the result survive when the dilemma is embedded in an MDP with temporal credit assignment (a public-goods cleanup task)? |
| 4 | [`04_deep_ensembles/`](04_deep_ensembles/) | When point estimates are replaced by a deep ensemble's predictive distribution, can epistemic uncertainty drive the same UCB-style cooperation in high-dimensional state spaces? |

`notes/` holds the paper outline and two research notes (`.docx`):
`paper_outline`, `rl_cooperation`, `game_decomposition`.

## Where the code lives

The environments and agents these notebooks use now live in the shared core:

| Notebook import | Module |
|---|---|
| `BanditEnvironment` | `snp_core.games.bandit_env` |
| `StagHuntGame`, `STAG`, `HARE`, ... | `snp_core.games.stag_hunt` |
| `PollutedRiverEnv` | `snp_core.games.sequential` |
| `ContextualBandit`, `UCBAgent`, `DecayingEpsilonGreedyAgent` | `snp_core.agents.bandit` |
| `EnsembleAgent`, `EpsilonGreedyAgent`, `SoftmaxAgent` | `snp_core.agents.deep` |
| `generate_data`, `train_ensemble`, `predict_mc_dropout`, ... | `snp_core.agents.deep.regressors` |

`02_repeated_games_ucb/ucb_testing_cooperation.ipynb` is the exception — its
`GridWorld` anonymity study is defined inline in the notebook.

## Running

From the repo root:

```bash
pip install -e ".[deep,notebooks]"
jupyter lab projects/ucb_cooperation
```

Strands 1 and 2 are tabular and run in seconds to minutes on CPU. Strands 3 and
4 use `torch`; the Polluted-River ensemble is slow on CPU and has historically
been run on Google Colab (reduce the episode/trial count for a local smoke
test).

## Status

Early research code. Each strand stands on its own; the cross-strand synthesis
lives in `notes/paper_outline.docx`.
