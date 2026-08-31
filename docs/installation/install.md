# Installation

If you have Python and pip installed, you can install ``ionhop`` with the command below:

```bash
pip install ionhop
```

All dependencies in the ``pyproject.toml`` file are automatically installed.

To verify that the package has been installed, run the command below in a Python console:

```python
import ionhop
from ionhop.lineshape import NMRProcessor
from ionhop.relaxometry import T1Functions
```

## Migrating from `nmrlineshapeanalyser` or `relaxometrynmr`

If you previously installed ``nmrlineshapeanalyser`` or ``relaxometrynmr``, switch to ``ionhop``:

```bash
pip uninstall nmrlineshapeanalyser relaxometrynmr
pip install ionhop
```

Existing code that imports from the old package names keeps working without changes, since those
packages now just depend on ``ionhop`` and re-export it. New code should import from ``ionhop``
directly.
