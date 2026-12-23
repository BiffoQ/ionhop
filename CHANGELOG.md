# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.1] - 2026-12-23

### Added

- Links to the IonHop web app, [www.ionhop.com](https://www.ionhop.com), in the README and the
  PyPI project page. The analysis code is unchanged.

## [0.1.0] - 2026-08-31

### Added

- Initial release of `ionhop`, merging `nmrlineshapeanalyser` and `relaxometrynmr` into a single
  package with two submodules: `ionhop.lineshape` and `ionhop.relaxometry`.
- `nmrlineshapeanalyser` and `relaxometrynmr` continue to be published as thin compatibility
  packages that depend on `ionhop` and re-export its `lineshape`/`relaxometry` modules
  respectively.

### Changed

- Nothing in the analysis code itself changed in this release; `ionhop.lineshape` is
  `nmrlineshapeanalyser` 0.1.17 unmodified, and `ionhop.relaxometry` is `relaxometrynmr` 0.0.7
  unmodified. See `docs/about/Changelog-nmrlineshapeanalyser.md` and
  `docs/about/Changelog-relaxometrynmr.md` for their pre-merge history.
