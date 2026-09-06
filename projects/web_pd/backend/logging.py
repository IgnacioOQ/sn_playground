"""Session data logging for the web app.

Delegates to ``snp_core.logging`` with this project's output directory
(``<repo-root>/data/sessions``).
"""

from pathlib import Path
from typing import Any, Dict, List, Optional

from snp_core.logging import episode as _episode

# <repo-root>/data/sessions  (this file: projects/web_pd/backend/logging.py)
PROJECT_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = PROJECT_ROOT / "data" / "sessions"


def ensure_data_dir() -> Path:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return DATA_DIR


def save_session_data(
    session_id: str,
    config: Dict[str, Any],
    history: List[Any],
    agent_score: int,
    human_score: int,
    agent_name: str,
    agent_type: str,
) -> str:
    return _episode.save_episode(
        session_id,
        history=history,
        agent_score=agent_score,
        human_score=human_score,
        agent_name=agent_name,
        agent_type=agent_type,
        config=config,
        output_dir=DATA_DIR,
    )


def load_session_data(session_id: str) -> Optional[Dict[str, Any]]:
    return _episode.load_episode(session_id, DATA_DIR)


def list_all_sessions() -> List[str]:
    return _episode.list_episodes(DATA_DIR)
