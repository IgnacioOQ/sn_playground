# Housekeeping Protocol

Recurring audit for the `sn_playground` monorepo: the shared core stays clean
and harness-agnostic, every project still builds and tests, and the docs match
what is on disk.

Run this after a merge, before a release, or on a routine cadence. Work from
the shared core outward to the projects. Compile the results into the **Latest
Report** section at the bottom (rename the previous one to **Previous Report**)
and copy it into `AGENTS_LOG.md`.

## Structure invariants

These must hold after every change:

1. **`snp_core` is harness-agnostic and torch-free by default.** `import
   snp_core`, `snp_core.games`, `snp_core.agents`, `snp_core.logging` must all
   succeed with only the base dependency (`numpy`) installed. Only
   `snp_core.agents.deep` may import `torch`, and it must raise a clear
   ImportError when torch is absent.
2. **Projects import from `snp_core`, never from each other.** `grep -rn "from
   projects" projects/ snp_core/` and `grep -rn "import projects" ...` return
   nothing.
3. **Shared logic lives in core.** A game, agent, or logging concern used by
   more than one project (or by a project and a test) belongs in `snp_core`,
   not copied into a project.
4. **Tests mirror the tree.** `tests/core/` mirrors `snp_core/`;
   `tests/projects/<name>/` holds per-project tests.

## Phase 1 — Context load

1. Read `AGENTS.md` and this file's previous **Latest Report**.
2. Confirm the layout in `README.md` still matches the tree
   (`find . -maxdepth 3 -type d -not -path "*/node_modules/*" -not -path "./.git/*"`).
3. Confirm `pyproject.toml` extras (`web`, `deep`, `notebooks`, `dev`) still
   cover every third-party import in the codebase.

**Exit:** layout and dependency declarations are current; prior baseline read.

## Phase 2 — Shared core

```bash
pip install -e ".[dev]"          # base + pytest, NO web/deep
python -c "import snp_core, snp_core.games, snp_core.agents, snp_core.logging"
python -c "import snp_core.agents.deep" ; # expect ImportError without torch
pytest tests/core -q
```

**Exit:** core imports clean without optional extras; `tests/core` green; the
deep subpackage fails loudly (not silently) when torch is missing.

## Phase 3 — Per-project checks

### web_pd

```bash
pip install -e ".[web,dev]"
pytest tests/projects/web_pd -q
cd projects/web_pd && python -m uvicorn backend.api.main:app --port 8000 &
#   GET /health -> {"status":"ok"};  play one full game via the frontend
cd frontend && npm install && npm run build
```

Verify a completed game writes `data/sessions/{session_id}.json` with the
documented schema (`session_id`, `metadata`, `final_scores`, `winner`,
`steps[]`).

### ucb_cooperation

```bash
pip install -e ".[deep,notebooks]"
```

- **JSON validity:** `for f in projects/ucb_cooperation/**/*.ipynb; do python -c
  "import json,sys; json.load(open(sys.argv[1]))" "$f"; done`
- **Import cells resolve:** every notebook imports from `snp_core.*`, not
  `src.*`; no `sys.path` manipulation.
- **Execution:** run each notebook end-to-end
  (`jupyter nbconvert --to notebook --execute --inplace
  --ExecutePreprocessor.timeout=600 <nb>`). The deep-ensemble notebooks
  (`03_*`, `04_*`) may be run with a reduced episode/trial count for a smoke
  test — record `smoke` rather than `pass` when you do.
- Record per notebook: `pass` / `smoke` / `error` / `n/a-pending`.

## Phase 4 — Repository health

- **Dependency drift:** `pip list --outdated` — note major-version jumps on
  `torch`, `numpy`, `fastapi`, `pydantic`.
- **Stray artifacts:** `find . -name "__pycache__" -o -name ".DS_Store" -o -name
  "*.ipynb_checkpoints"` — none tracked (`git ls-files | grep -E "pycache|DS_Store"`).
- **Notebook output bloat:** notebooks ≫ 1 MB carry embedded images; clear
  outputs before committing (`jupyter nbconvert --clear-output --inplace`).
- **Doc freshness:** README project table, per-project READMEs, and
  `projects/ucb_cooperation/notes/` still describe what the code does.

## Phase 5 — Report & close

1. Rename `## Latest Report` to `## Previous Report`.
2. Append a new `## Latest Report` from the template below.
3. Bump nothing else; file follow-ups where the team tracks them.
4. Copy the report into `AGENTS_LOG.md`.

## Quick reference

```
[ ] Phase 1  Layout matches README; extras cover all imports; prior report read
[ ] Phase 2  Core imports w/o extras; tests/core green; deep guarded
[ ] Phase 3  web_pd: tests + API smoke + frontend build + session JSON
             ucb_cooperation: JSON valid; imports resolve; notebooks executed
[ ] Phase 4  No dependency-drift surprises; no stray artifacts; docs current
[ ] Phase 5  Latest Report appended and copied to AGENTS_LOG.md
```

## Latest Report Template

````markdown
## Latest Report

**Date:** YYYY-MM-DD
**Trigger:** {routine | post-merge | pre-release | post-incident}

### Structure invariants
- Core torch-free import: pass | FAIL
- No cross-project imports: pass | FAIL

### Tests
- tests/core: N passed / N skipped
- tests/projects/web_pd: N passed / N skipped

### web_pd
- API smoke: pass | fail
- Frontend build: pass | fail
- Session JSON schema: verified | issue

### ucb_cooperation
- 01_imprecise_probabilities/ucb_initialization_study.ipynb: {pass|smoke|error|n/a}
- 02_repeated_games_ucb/stag_hunt_egreedy_vs_ucb.ipynb: ...
- 02_repeated_games_ucb/ucb_testing_cooperation.ipynb: ...
- 03_sequential_games_ucb/polluted_river_public_goods.ipynb: ...
- 04_deep_ensembles/uncertainty_estimation_sandbox.ipynb: ...
- 04_deep_ensembles/deep_ensemble_polluted_river.ipynb: ...

### Repository health
- Dependencies: in sync | N outdated
- Stray artifacts: none | listed
- Docs: current | N drift items

### Notable events / follow-ups
- ...
````

## Latest Report

**Date:** 2026-09-06
**Trigger:** post-merge — monorepo refactor (uncertainty_cooperation folded in;
`snp_core` extracted).

### Structure invariants
- Core torch-free import: pass
- No cross-project imports: pass

### Tests
- tests/core: 60 passed / 1 skipped (deep — no torch)
- tests/projects/web_pd: 13 passed / 0 skipped (with `[web,dev]` installed)

### web_pd
- API smoke: pass (`/health`, init, full game via TestClient)
- Frontend build: not run this pass (no code changes under `frontend/`)
- Session JSON schema: verified via `tests/projects/web_pd/test_engine.py`

### ucb_cooperation
- Import cells rewired `src.*` -> `snp_core.*`; `sys.path` shims removed;
  kernelspec normalised to `python3`.
- 01 / 02a / 02b: execution sweep in progress at time of writing.
- 03 / 04a / 04b: n/a-pending (require `[deep]`; not installed in this env).

### Repository health
- Dependencies: `pyproject.toml` replaces the old `requirements*.txt` /
  `setup.sh`.
- Stray artifacts: `__pycache__` purged from the index; `.gitignore` rewritten.
- Docs: README, HOUSEKEEPING, AGENTS_LOG updated this pass.

### Notable events / follow-ups
- `02_repeated_games_ucb/ucb_testing_cooperation.ipynb` keeps its embedded
  `GridWorld` / anonymity-study classes (not present in the old `src/`); left
  notebook-local.
- Standalone `uncertainty_cooperation` repo to be deleted once notebook
  execution is confirmed against `snp_core`.
- Follow-up: a learning agent (UCB / ensemble) vs a human in `web_pd` needs
  per-session agent-state persistence — not built in this refactor.
