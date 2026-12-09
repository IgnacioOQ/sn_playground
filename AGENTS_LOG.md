# Agents Log

## Intervention History

### Python course: review notebook for week 9
**Date:** 2026-12-09
**AI Assistant:** Claude Code (Opus 5.5)
**Summary:** Added `python_course/lectures/09_review_and_exam_preparation.ipynb` for the review session on 2026-12-10.
- Reviews sessions 1–8 with "predict the output" blocks; answers are hidden and can be checked by running them.
- Covers the common structure of the grid models: neighborhoods, wrap-around, copies and synchronous updates.
- Adds two new models: SIS contagion (a subclass of the session 8 `Agent`) and conventions on a grid as a social norms model, each with a pseudo-code exercise. The conventions model explores its parameter space twice, as in session 6: with nested for loops over chosen values, and by random sampling into a `parameter_space` dictionary.
- Ends with a practice exam in the mock-exam format: 12 multiple-choice questions and 2 pseudo-code exercises.
- No UCB or softmax bandits (too advanced for the course).
- Every stated answer was checked by running it when the notebook was built. The notebook runs top to bottom without errors (nbclient, about 13 s) and is saved without outputs.

### Python course: organized the material
**Date:** 2026-12-09
**AI Assistant:** Claude Code (Opus 5.5)
**Summary:** Moved the Drive exports for `python_course/` into a layout by type.
- `syllabus/`, `lectures/` (NN_topic), `tutorials/` (tutorial_NN), `exams/`, `extras/`, `archive/`.
- The newer Drive copy of lecture 8 is now the current one. The 2026-12-02 version moved to `archive/` (`git mv`).
- `bibliography/` stays local and gitignored because it holds copyrighted PDFs. `readings.md` lists the references instead.
- Added `python_course/README.md` with a table mapping syllabus weeks to notebooks, and a Courses section to the root README.
- Deleted the two zips after checking that all their files were extracted. Added `*.zip` to `.gitignore`.
- Notebook contents were not changed.

### Python course: games on a grid in notebook 8
**Date:** 2026-12-02
**AI Assistant:** Claude Code (Opus 5.5)
**Summary:** Edited `python_course/8_Grid_Models_with_Classes__Contagion_and_Social_Norms.ipynb`.
- Removed the empathy toy model.
- Added Stag Hunt and Prisoner's Dilemma on a grid, played by regular bandits.
- Moved the game theory text from section 3 to section 2.2, and removed section 3.
- Left the contagion code unchanged.

### Docs: social media & research resources list
**Date:** 2026-09-28
**AI Assistant:** Claude Code (Opus 5.5)
**Summary:** Added `AI_AGENTS/SOCIAL_MEDIA_RESOURCES.md`, a described list of
resources for social media data collection (4CAT) and literature search (dblp).
Extended the same day after web research with minet, OSoMe, the Bluesky API,
the platform research programs (Meta, TikTok, YouTube, Reddit), SNAP,
OpenAlex and Semantic Scholar.

### Monorepo refactor: shared `snp_core` + `projects/`
**Date:** 2026-09-06
**AI Assistant:** Claude Code (Sonnet 5)
**Summary:** Folded the standalone `uncertainty_cooperation` repo into
`sn_playground` and extracted a shared, harness-agnostic core.

- **New `snp_core/` package** (installable via `pyproject.toml`, extras
  `web` / `deep` / `notebooks` / `dev`):
  - `protocols.py` — `Action`, `Observation`, `Transition`, and the
    `Agent` / `MatrixGame` structural interfaces.
  - `games/` — generic `MatrixGame` + `prisoners_dilemma` / `stag_hunt` /
    `hawk_dove` presets + registry; verbatim `StagHuntGame` and
    `BanditEnvironment` for notebook compatibility; `sequential/PollutedRiverEnv`.
  - `agents/` — `fixed.py` (protocol-compliant TitForTat/AlwaysCoop/AlwaysDefect/
    Random on a new `observe(Transition)` interface), `bandit.py` (UCB, decaying
    ε-greedy, contextual bandit — native interface), `deep/` (Ensemble/DQN/
    regressors, torch-guarded).
  - `logging/episode.py` — shared JSON episode logger (generalised from the web
    app's `backend/logging.py`; same on-disk schema).
- **`projects/web_pd/`** — the FastAPI backend + React frontend, moved and
  rewired to import from `snp_core`. API contract unchanged. `backend/agents.py`
  and `backend/environment.py` are now thin adapters; `GameSession` builds a
  `Transition` and calls `agent.observe(...)`.
- **`projects/ucb_cooperation/`** — the four research strands (notebooks + `notes/`).
  Import cells rewired `src.* → snp_core.*`; `sys.path` shims removed;
  kernelspec normalised to `python3`.
- **Tests:** old `tests/test_*.py` replaced by `tests/core/` (60 passed, 1
  skipped without torch) and `tests/projects/web_pd/` (engine + HTTP, 13 passed
  with `[web,dev]`).
- **Docs:** root `README.md`, `HOUSEKEEPING.md` (monorepo-aware, merged from
  both repos), and `projects/ucb_cooperation/README.md` rewritten.
- **Housekeeping:** `__pycache__` purged from the git index; `.gitignore`
  rewritten; `requirements*.txt` / `setup.sh` superseded by `pyproject.toml`.
- **Follow-up:** learning-agent-vs-human in `web_pd` needs per-session agent
  state persistence — not built here.

---

### Housekeeping Report
**Date:** 2026-01-20
**AI Assistant:** Antigravity
**Summary:** Executed housekeeping protocol for Iterated Prisoners Dilemma project.
- **Dependency Network:** Updated with full project structure from environment.py → agents.py → engine → api → frontend
- **Tests:** 20 tests passed (10 in test_agents.py, 10 in test_environment.py) in 0.04s
- **Data Logging:** Verified 2 sessions saved to data/sessions/ with correct JSON format
- **Browser Integration:** Verified full game playthrough with TitForTat agent

---

### Project Creation: Iterated Prisoners Dilemma
**Date:** 2026-01-20
**AI Assistant:** Antigravity
**Summary:** Created complete iterated prisoners dilemma simulation from scratch.
- **Backend:** Python/FastAPI with environment (payoff matrix), agents (TitForTat, AlwaysCooperate, AlwaysDefect, Random), engine (config, state, model), API (routes, session)
- **Frontend:** React/TypeScript with premium dark theme UI
- **Data Logging:** Auto-save session data to JSON on game completion
- **Tests:** 20 unit tests for environment and agent behavior
- **Files Created:** 15+ files across backend/, frontend/, tests/

---

### Bug Fix: Advanced Analysis (Shape Mismatch)
**Date:** 2024-05-22
**Summary:** Fixed RuntimeError in `advanced_experiment_interface.ipynb`.
- **Issue:** `compute_policy_metrics` in `src/analysis.py` passed 1D inputs `(100, 1)` to agents expecting 2D inputs `(100, 2)`.
- **Fix:** Created `src/advanced_analysis.py` with `compute_advanced_policy_metrics`.
- **Details:** The new function constructs inputs as `[p, t]` with `t` fixed at 0 (default).
- **Files Modified:** `src/advanced_simulation.py` updated to use the new analysis function.

### Bug Fix: Notebook NameError
**Date:** 2024-05-22
**Summary:** Fixed NameError in `advanced_experiment_interface.ipynb`.
- **Issue:** The variable `ep_id` was used in a print statement but was undefined in the new JSON saving block.
- **Fix:** Removed the erroneous print statement and cleanup old comments. Validated that the correct logging uses `current_step_info['episode_count']`.
