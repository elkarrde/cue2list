# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.2] - 2026-12-23

### Fixed
- No longer crashes when neither the disc nor a track has a PERFORMER; the
  performer is left out of the track line instead.
- CUE files starting with a UTF-8 byte order mark no longer lose their first line.
- Trailing whitespace after a directive no longer makes it (or its track) disappear.
- Refuses to run when the output would overwrite the input file, e.g. a cue sheet
  named `.txt` converted to `txt`.

### Added
- Unit tests (`python3 -m unittest`).

## [1.0.1] - 2026-06-21

### Changed
- Install instructions now use `pipx install cue2list` from PyPI as the primary
  method, with the `git+` repo URL kept as a "latest from source" alternative.

## [1.0.0] - 2026-06-21

First public release, [published to PyPI](https://pypi.org/project/cue2list/).

### Added
- CLI to parse CD Audio CUE sheets (`.cue`) into a Markdown or plain-text tracklist.
- Packaging metadata (`pyproject.toml`) with the `cue2lst` console-script entry point.
- Single-source version via `cue2lst.__version__`.
- `curl` single-file and `pipx`/`pip` installation paths.
- MPL-2.0 license.

[1.0.2]: https://codeberg.org/elkarrde/Cue2List/compare/v1.0.1...v1.0.2
[1.0.1]: https://codeberg.org/elkarrde/Cue2List/compare/v1.0.0...v1.0.1
[1.0.0]: https://codeberg.org/elkarrde/Cue2List/releases/tag/v1.0.0
