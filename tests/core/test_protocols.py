"""Tests for the shared vocabulary and interfaces."""

from snp_core.protocols import Action, Agent, MatrixGame, Observation, Transition


class TestAction:
    def test_values(self):
        assert Action.COOPERATE.value == "cooperate"
        assert Action.DEFECT.value == "defect"

    def test_from_string(self):
        assert Action("cooperate") is Action.COOPERATE
        assert Action("defect") is Action.DEFECT

    def test_is_str(self):
        assert Action.COOPERATE == "cooperate"
        assert str(Action.DEFECT) == "defect"


class TestTransition:
    def test_construction_and_reward_alias(self):
        t = Transition(
            own_action=Action.COOPERATE,
            opponent_action=Action.DEFECT,
            own_payoff=0.0,
            opponent_payoff=5.0,
            round_index=3,
        )
        assert t.reward == 0.0
        assert t.opponent_payoff == 5.0
        assert t.round_index == 3

    def test_frozen(self):
        t = Transition(Action.COOPERATE, Action.COOPERATE, 3, 3)
        try:
            t.own_payoff = 9  # type: ignore[misc]
        except Exception as exc:  # dataclasses.FrozenInstanceError
            assert "FrozenInstanceError" in type(exc).__name__
        else:  # pragma: no cover
            raise AssertionError("Transition should be immutable")


class TestObservation:
    def test_defaults(self):
        obs = Observation()
        assert obs.round_index == 0
        assert obs.own_history == ()
        assert obs.context is None


class TestStructuralTyping:
    def test_matrix_game_runtime_checkable(self):
        from snp_core.games import prisoners_dilemma

        assert isinstance(prisoners_dilemma(), MatrixGame)

    def test_agent_runtime_checkable(self):
        from snp_core.agents import TitForTatAgent

        assert isinstance(TitForTatAgent(), Agent)
