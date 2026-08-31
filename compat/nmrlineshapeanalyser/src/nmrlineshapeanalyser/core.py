"""Re-export of :mod:`ionhop.lineshape.core` under the legacy module path.

Keeps ``from nmrlineshapeanalyser.core import NMRProcessor`` working.
"""

from __future__ import annotations

from ionhop.lineshape.core import *  # noqa: F401,F403
from ionhop.lineshape.core import NMRProcessor

__all__ = ["NMRProcessor"]
