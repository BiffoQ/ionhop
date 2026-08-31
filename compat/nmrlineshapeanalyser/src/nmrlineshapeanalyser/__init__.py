"""Legacy distribution name for :mod:`ionhop.lineshape`.

The implementation lives in ``ionhop``. This package re-exports it so that
existing ``import nmrlineshapeanalyser`` code keeps working unchanged.
"""

from __future__ import annotations

from ionhop import __version__
from ionhop.lineshape import NMRProcessor

__all__ = ["NMRProcessor", "__version__"]
