# sn_playground

A playground for computational experiments on **social norms** — cooperation,
coordination, and the representation of uncertainty in social dilemmas.

The repo is a monorepo: a small shared core plus independent projects that each
bring their own harness (a web app, a set of research notebooks, ...).

```
sn_playground/
├── snp_core/                  # shared primitives — importable package
│   ├── protocols.py           #   Action / Observation / Transition + interfaces
│   ├── games/                 #   MatrixGame, PD / Stag Hunt / Hawk-Dove, Polluted-River MDP
│   ├── agents/                #   fixed strategies, tabular bandits, (optional) deep RL
│   └── logging/               #   shared JSON episode logger
├── projects/
│   ├── web_pd/                # human-vs-agent iterated Prisoner's Dilemma web app
│   │   ├── backend/           #   FastAPI
│   │   └── frontend/          #   React + Vite + TypeScript
│   └── ucb_cooperation/       # research: does UCB-style uncertainty drive cooperation?
│       └── 0{1..4}_*/         #   four notebook strands + notes/
├── data/sessions/             # completed web_pd games (JSON, one per session)
├── tests/
│   ├── core/                  # mirrors snp_core/
│   └── projects/<name>/       # per-project tests
├── pyproject.toml             # snp_core package + optional extras
├── HOUSEKEEPING.md            # recurring audit protocol
└── AGENTS.md / AGENTS_LOG.md  # AI-assistant workflow + intervention log
```

## Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[web,dev]"          # core + web app + test tooling
pip install -e ".[deep,notebooks]"   # add torch + jupyter for ucb_cooperation
```

Extras: `web` (FastAPI/uvicorn/pydantic), `deep` (torch), `notebooks`
(matplotlib/seaborn/tqdm/jupyter), `dev` (pytest/httpx/nbconvert).

## Test

```bash
pytest                 # whole suite; deep tests skip without torch
pytest tests/core      # just the shared core
```

## The shared core

`snp_core` is **harness-agnostic and torch-free by default**. A *game* maps a
joint action to payoffs; an *agent* selects an action and learns from a
`Transition`. Everything project-specific (HTTP routes, React UI, experiment
sweeps, plotting) stays in its project folder. Projects import from `snp_core`,
never from each other.

- Fixed strategies (`snp_core.agents.fixed`) implement the `Agent` protocol:
  `select_action(observation)` / `observe(transition)` / `reset()`.
- Tabular and deep learners keep their native research interfaces and are
  driven directly by the notebooks.

## Projects

| Project | What it is | Run |
|---|---|---|
| [`web_pd`](projects/web_pd/) | Human plays iterated PD against a scripted agent; sessions logged to `data/sessions/` | `cd projects/web_pd && uvicorn backend.api.main:app --reload` + `cd frontend && npm run dev` |
| [`ucb_cooperation`](projects/ucb_cooperation/) | Four notebook strands on uncertainty-driven cooperation (UCB vs ε-greedy/softmax) | `pip install -e ".[deep,notebooks]"` then `jupyter lab projects/ucb_cooperation` |

## Courses

Teaching material, separate from `snp_core` and the projects:

| Folder | What it is |
|---|---|
| [`python_course`](python_course/) | *Computational Methods in Philosophy, Introduction to Python* (MCMP, Winter 2026/27): lecture, tutorial and exam notebooks for Colab, with a week-by-week guide in its README |
| `sn_course/` | Social-norms course material (Formal Models of Social Norms, Digital Social Norms), still as zipped Drive exports: not organized yet and not tracked |

## Adding a project

1. `projects/<name>/` with its own `README.md`.
2. Reuse `snp_core` games / agents / logger; put project-only code under the
   project folder.
3. Tests go in `tests/projects/<name>/` (add a `conftest.py` there if the
   project needs its source dir on `sys.path`).
4. Add a row to the table above and a checklist entry in `HOUSEKEEPING.md`.

## License

[MIT](LICENSE). © 2026 Ignacio Ojea Quintana.
