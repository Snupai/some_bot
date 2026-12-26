import asyncio
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@pytest.fixture
def fast_sleep(monkeypatch):
    """Cap asyncio.sleep, so retry and reconnect backoffs don't run in real time."""
    real_sleep = asyncio.sleep

    async def capped(delay, result=None):
        return await real_sleep(min(delay, 0.01), result)

    monkeypatch.setattr(asyncio, "sleep", capped)
