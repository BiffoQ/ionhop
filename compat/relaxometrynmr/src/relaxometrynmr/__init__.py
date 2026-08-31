"""Legacy distribution name for :mod:`ionhop.relaxometry`.

The implementation lives in ``ionhop``. This package re-exports it so that
existing ``import relaxometrynmr`` code keeps working unchanged.
"""

from __future__ import annotations

from ionhop import __version__
from ionhop.relaxometry import T1Functions

__all__ = ["T1Functions", "__version__"]
