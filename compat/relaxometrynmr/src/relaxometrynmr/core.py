"""Re-export of :mod:`ionhop.relaxometry.core` under the legacy module path.

Keeps ``from relaxometrynmr.core import T1Functions`` working.
"""

from __future__ import annotations

from ionhop.relaxometry.core import *  # noqa: F401,F403
from ionhop.relaxometry.core import T1Functions

__all__ = ["T1Functions"]
