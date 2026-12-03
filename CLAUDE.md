## Hard rules
- Python: always single quotes, never double quotes.
- Every pushbutton ships an `icon.png` (square) and a `bundle.yaml` with at least `title`, `tooltip` and `author`.
- Scripts must run on IronPython 2.7 (pyRevit default) unless the bundle explicitly opts into another engine: no f-strings, no Python-3-only syntax.
- Never edit files on the live network share. All changes go through a branch and a PR to `master`.
- No hard-coded drive letters or user-specific paths (use UNC paths or paths relative to `__file__`), and scripts must never write files into the extension folder.
