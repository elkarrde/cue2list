# Status

*Last updated: 2026-12-23*

| Field | Value |
|:--|:--|
| Phase | released |
| Version | v1.0.2 (tagged; PyPI upload pending, PyPI has v1.0.1) |
| Build | n/a (Python script) — `dist/` holds 1.0.1 and 1.0.2 sdists + wheels |
| Tests | `python3 -m unittest` (`test_cue2lst.py`) |
| Deployed | live at <https://iso3200.net/cue2list/> |
| Blocker | none |

## Notes

The CLI (`cue2lst.py`) is functional and a GitHub mirror exists. The Hugo docs
site on the `pages` branch is deployed and answering at
<https://iso3200.net/cue2list/>.

Released 2026-06-21: `v1.0.0` and `v1.0.1` are tagged and on the Codeberg remote,
and `dist/` holds `cue2list-1.0.1.tar.gz` + `cue2list-1.0.1-py3-none-any.whl`.
There is no Codeberg *release object* attached to either tag — nothing is owed,
since a pure script has no binary to attach, but create one if the tags should
have a download page.

Version 1.0.2 (bug fixes and unit tests, see `CHANGELOG.md`) was tagged and built
2026-12-23; it still needs a PyPI upload.
