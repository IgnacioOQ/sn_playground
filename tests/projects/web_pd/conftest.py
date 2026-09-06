"""Put the web_pd project source on sys.path so ``import backend...`` resolves."""

import sys
from pathlib import Path

_WEB_PD = Path(__file__).resolve().parents[3] / "projects" / "web_pd"
if str(_WEB_PD) not in sys.path:
    sys.path.insert(0, str(_WEB_PD))
