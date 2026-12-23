# ``ionhop``: ss-NMR lineshape and relaxation analysis made easy

``ionhop`` is an open-source Python package for solid-state NMR data analysis. It merges two
previously separate tools into one install:

- **``ionhop.lineshape``**: peak deconvolution and lineshape analysis for 1D spectra
  (formerly published as ``nmrlineshapeanalyser``)
- **``ionhop.relaxometry``**: relaxation time analysis, T1, T1_rho and T2
  (formerly published as ``relaxometrynmr``)

Both modules are compatible with Bruker's NMR data; the lineshape module also accepts spectrum
data saved as CSV.

> Prefer not to install anything? IonHop also runs in the browser at [www.ionhop.com](https://www.ionhop.com): lineshapes, relaxation, quadrupolar and CSA tensors, and ion migration barriers.

# Why ``ionhop``?

## Lineshape analysis (`ionhop.lineshape`)
  - easy and fast processing of either lineshape spectral analysis or peak deconvolution
  - works directly from processed Bruker data, e.g. ``data/single_peak/10/pdata/1``
  - for the optimisation, you only need to input the peak position(s), it does the rest
  - freedom to fix or optimise position(s), amplitude, width, or eta (Gaussian/Lorentzian mixing)
    for each peak independently
  - detailed Pseudo-Voigt fit statistics saved to a txt file
  - peak deconvolution reports the percentage contribution of each peak
  - exports fit and data as CSV and the fit as a publication-quality PNG

## Relaxometry (`ionhop.relaxometry`)
  - streamlines T1, T1_rho and T2 analysis and cuts analysis time by more than 50%
  - built-in mono-, di-, tri-, and stretched-exponential models for simple to complex
    relaxation behaviour
  - automatic delay-list detection (vdlist, vplist, vclist)
  - zero-filling, 0th/1st-order phase correction, Gaussian apodisation
  - trapezoid and Simpson's-rule numerical integration for peak area
  - full-spectrum and zoomed-in views for context and detail

See the User Guide for worked examples of each module.

# Migrating from `nmrlineshapeanalyser` or `relaxometrynmr`

Both packages still install, but they now depend on `ionhop` and re-export it, so existing imports
keep working:

```python
from nmrlineshapeanalyser.core import NMRProcessor   # still works
from ionhop.lineshape import NMRProcessor             # preferred
```

New code should target `ionhop` directly.
