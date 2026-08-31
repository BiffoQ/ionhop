# `nmrlineshapeanalyser`

This is the legacy distribution name for the lineshape module of
[`ionhop`](https://pypi.org/project/ionhop/). It contains no code of its own: it
installs `ionhop` and re-exports `ionhop.lineshape` so that existing imports keep
working.

```python
from nmrlineshapeanalyser.core import NMRProcessor   # still works
from ionhop.lineshape import NMRProcessor            # preferred
```

New projects should depend on `ionhop`, which ships both the lineshape and the
relaxometry analysis in one install. Source, issues and documentation all live at
<https://github.com/BiffoQ/ionhop>.
