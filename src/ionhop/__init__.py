"""ionhop: solid-state NMR lineshape deconvolution and relaxation analysis.

Two analysis modules share one install:

- :mod:`ionhop.lineshape` for peak deconvolution and lineshape analysis
- :mod:`ionhop.relaxometry` for T1, T1_rho and T2 relaxation analysis

Example
-------
>>> from ionhop.lineshape import NMRProcessor
>>> from ionhop.relaxometry import T1Functions
"""

from __future__ import annotations

__version__ = "0.1.0"

__all__ = ["__version__", "lineshape", "relaxometry"]
