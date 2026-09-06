"""Engine-level tests for the web PD app (no HTTP layer needed)."""

import pytest

pytest.importorskip("pydantic", reason="requires the 'web' extra")

from backend.engine.config import SimulationConfig  # noqa: E402
from backend.engine.model import GameSession
from backend.environment import Action, PayoffMatrix, PrisonersDilemmaEnvironment


class TestEnvironmentAdapter:
    def test_payoffs_match_classic_pd(self):
        env = PrisonersDilemmaEnvironment()
        assert env.calculate_payoffs(Action.COOPERATE, Action.COOPERATE) == (3, 3)
        assert env.calculate_payoffs(Action.DEFECT, Action.DEFECT) == (1, 1)
        assert env.calculate_payoffs(Action.DEFECT, Action.COOPERATE) == (5, 0)
        assert env.calculate_payoffs(Action.COOPERATE, Action.DEFECT) == (0, 5)

    def test_payoff_description_shape(self):
        desc = PrisonersDilemmaEnvironment().get_payoff_description()
        assert desc["labels"] == {"T": 5, "R": 3, "P": 1, "S": 0}
        assert all(isinstance(v, int) for v in desc["labels"].values())

    def test_payoff_matrix_validates_constraints(self):
        import pytest

        with pytest.raises(ValueError):
            PayoffMatrix(temptation=1, reward=3, punishment=2, sucker=0)


class TestGameSession:
    def _run_full_game(self, agent_type="tit_for_tat", num_rounds=5, human_plays=Action.COOPERATE):
        config = SimulationConfig(num_rounds=num_rounds, agent_type=agent_type)
        session = GameSession.create(config, session_id="test-session")
        while not session.is_game_over():
            session.step(human_plays.value)
        return session

    def test_tit_for_tat_cooperates_when_human_cooperates(self):
        session = self._run_full_game()
        state = session.get_state()
        assert state.game_over is True
        assert state.current_round == 5
        # Mutual cooperation for 5 rounds -> 15 each
        assert state.agent_score == 15
        assert state.human_score == 15
        assert all(r.agent_action == "cooperate" for r in state.history)

    def test_tit_for_tat_retaliates(self):
        session = self._run_full_game(human_plays=Action.DEFECT, num_rounds=3)
        history = session.get_state().history
        # Round 1 agent cooperates, then mirrors the defection
        assert history[0].agent_action == "cooperate"
        assert history[1].agent_action == "defect"
        assert history[2].agent_action == "defect"

    def test_session_file_written_on_completion(self, tmp_path, monkeypatch):
        import backend.logging as logmod

        monkeypatch.setattr(logmod, "DATA_DIR", tmp_path)
        session = self._run_full_game(num_rounds=4)
        saved = logmod.load_session_data(session.session_id)
        assert saved is not None
        assert saved["metadata"]["num_rounds"] == 4
        assert len(saved["steps"]) == 4
        assert saved["steps"][-1]["done"] is True

    def test_unknown_agent_type_falls_back(self):
        session = self._run_full_game(agent_type="does_not_exist", num_rounds=2)
        assert session.get_state().game_over is True
