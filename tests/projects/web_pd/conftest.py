"""Test setup for the web_pd project.

- Put the project source on sys.path so ``import backend...`` resolves.
- Redirect episode logging to a temp dir so tests never write into the real
  ``data/sessions/``.
"""

import sys
from pathlib import Path

import pytest

_WEB_PD = Path(__file__).resolve().parents[3] / "projects" / "web_pd"
if str(_WEB_PD) not in sys.path:
    sys.path.insert(0, str(_WEB_PD))


@pytest.fixture(autouse=True)
def _isolate_session_dir(tmp_path, monkeypatch):
    """Every web_pd test writes sessions under its own tmp_path."""
    import backend.logging as logmod

    monkeypatch.setattr(logmod, "DATA_DIR", tmp_path / "sessions")
