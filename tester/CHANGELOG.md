# Changelog

## 0.1.0

- First installable release: `pip install` gives a `skilltest` command (also `python -m skilltest`).
- Public cases ship inside the package; `--cases` defaults to them from any folder.
- `--judge-cmd` sends the truth check and the AI judge to any command, so the judge can be a different model family. `examples/gemini_judge.py` is a standard-library Gemini example.
- Unit tests and a GitHub Actions workflow.
- MIT license for `tester/`.
