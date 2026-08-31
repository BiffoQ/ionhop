# `relaxometrynmr`

This is the legacy distribution name for the relaxometry module of
[`ionhop`](https://pypi.org/project/ionhop/). It contains no code of its own: it
installs `ionhop` and re-exports `ionhop.relaxometry` so that existing imports keep
working.

```python
from relaxometrynmr.core import T1Functions   # still works
from ionhop.relaxometry import T1Functions    # preferred
```

New projects should depend on `ionhop`, which ships both the lineshape and the
relaxometry analysis in one install. Source, issues and documentation all live at
<https://github.com/BiffoQ/ionhop>.
