# TODO

Future ideas, no particular priority.

- **Add a `Makefile` to automate the PyPI release flow.** Wrap the manual steps
  (`rm -rf dist/` → `python -m build` → `twine check dist/*` → `twine upload dist/*`
  → `git tag` + `git push --tags`) behind targets like `build`, `check`, `publish`,
  `clean`, and `tag`. Single-source the version from `cue2lst.__version__`. Needs
  `twine >= 6.1` (older twine chokes on the Metadata-Version 2.4 that the MPL-2.0
  SPDX license expression produces).
- **Read CUE files that aren't UTF-8.** Older sheets are often Latin-1 or
  Windows-1252; they currently stop with a "can't decode byte" error. Fall back to
  another encoding when UTF-8 fails, or add an `--encoding` option. Most likely of
  the three parser limitations here to come up with real files.
- **Warn about tracks with no TITLE.** They are skipped silently and the exit code
  is still 0, so a missing track is easy to overlook.
- **Accept unquoted values.** `TITLE Song` and `PERFORMER Artist` aren't recognised;
  only quoted values are, although CUE allows single words without quotes.
