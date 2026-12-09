# Computational Methods in Philosophy — Introduction to Python

Course material for the MCMP course (Winter Term 2026/27): basic Python for
philosophy and the digital humanities, built around **simulating social
dynamics** — segregation, contagion, social norms and opinion dynamics on grids
and networks. The notebooks are written to run on Google Colab.

The syllabus is in [`syllabus/`](syllabus/); the readings are listed in
[`readings.md`](readings.md).

## Layout

```
python_course/
├── syllabus/      course syllabus (PDF)
├── lectures/      lecture notebooks, NN_<topic>.ipynb
├── tutorials/     tutorial (exercise) notebooks, tutorial_NN.ipynb
├── exams/         mock exam (with and without solutions), final-project criteria
├── extras/        stand-alone notebooks outside the weekly sequence
├── archive/       superseded versions, kept for reference
└── bibliography/  reading PDFs — local only, gitignored (copyrighted)
```

## Schedule

Lecture numbers are the notebooks' own. Lectures 1–9 were revised for the
2026/27 term and follow the syllabus week by week. Lectures 10–13 and most
tutorials come from the 2024/25 run, so their match to the 2026/27 weeks is
approximate.

| Week | Date | Syllabus topic | Lecture | Tutorial |
|---|---|---|---|---|
| 1 | 15/10 | Introduction, setup, basic concepts | [01](lectures/01_introduction_and_basics.ipynb) | [01](tutorials/tutorial_01.ipynb) — basic types, lists |
| 2 | 22/10 | Lists, dictionaries, numpy arrays | [02](lectures/02_imperative_programming.ipynb) | [02](tutorials/tutorial_02.ipynb) — loops, dictionaries, arrays |
| 3 | 29/10 | Functions, recursion | [03](lectures/03_functional_programming.ipynb) | [03](tutorials/tutorial_03.ipynb) — recursion, first grid model |
| 4 | 05/11 | Cellular automata, Game of Life | [04](lectures/04_game_of_life_and_turing.ipynb) | [04](tutorials/tutorial_04.ipynb) — grid, dynamics, plots |
| 5 | 12/11 | Computational modeling, Schelling segregation | [05](lectures/05_segregation_models_and_methodological_individualism.ipynb) | [05](tutorials/tutorial_05.ipynb) — Lehrer–Wagner (stub) |
| 6 | 19/11 | Parameter spaces, data sets, plotting | [06](lectures/06_idealizations_and_robustness_in_simulation_models.ipynb) | [06](tutorials/tutorial_06.ipynb) — Axelrod's culture model |
| 7 | 26/11 | Classes | [07](lectures/07_object_oriented_programming.ipynb) | [07](tutorials/tutorial_07.ipynb) — an ABM with classes |
| 8 | 03/12 | Grid models with classes: contagion, social norms | [08](lectures/08_grid_models_with_classes_contagion_and_social_norms.ipynb) | [08](tutorials/tutorial_08.ipynb) — exam-style exercises |
| 9 | 10/12 | Review, exam preparation | [09](lectures/09_review_and_exam_preparation.ipynb) | [Mock exam](exams/mock_exam.ipynb) ([solutions](exams/mock_exam_solutions.ipynb)) |
| 10 | 17/12 | Hegselmann–Krause model | [11](lectures/11_hegselmann_krause.ipynb) | [11](tutorials/tutorial_11.ipynb) — HK exercises |
| 13 | 07/01 | Wisdom of the crowds, jury theorems | [10](lectures/10_moving_towards_social_epistemology.ipynb) | — |
| 14 | 14/01 | Network epistemology (Zollman) | [10](lectures/10_moving_towards_social_epistemology.ipynb), [13](lectures/13_armed_bandits.ipynb) | [09](tutorials/tutorial_09.ipynb) — Zollman's framework |
| 15 | 21/01 | Network models: segregation, diffusion, norms | [12](lectures/12_contagion_and_segregation_on_networks.ipynb) | — |
| 16 | 28/01 | Hegselmann–Krause on networks | [11](lectures/11_hegselmann_krause.ipynb) | [11](tutorials/tutorial_11.ipynb) |
| 17 | 04/02 | Review, project abstracts | [Final-project criteria](exams/final_project_evaluation_criteria.ipynb) | — |

Not tied to a syllabus week:

- [`lectures/14_sentiment_analysis.ipynb`](lectures/14_sentiment_analysis.ipynb):
  text as data and sentiment analysis, as a bridge to opinion dynamics.
- [`extras/anonymity_in_social_norms_with_grids.ipynb`](extras/anonymity_in_social_norms_with_grids.ipynb)
- [`extras/replicator_dynamics_with_widget.ipynb`](extras/replicator_dynamics_with_widget.ipynb)

`archive/` holds two earlier versions of lecture 8: the `_old` draft and the
2026-12-02 version, which the current lecture replaces with a synchronous
contagion update.
