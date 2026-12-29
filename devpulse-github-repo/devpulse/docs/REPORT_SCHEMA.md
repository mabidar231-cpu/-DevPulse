# JSON report schema (overview)

The `--format json` output contains:

- `tool`, `version`, `root`: report metadata.
- `summary`: counts, total bytes, and the heuristic score.
- `extensions`: file counts grouped by extension.
- `findings`: list of objects with `severity`, `code`, `path`, `message`, and optional `line`.

Severity values are `high`, `warning`, and `info`. Consumers should use `code` as the stable machine-readable identifier and treat message text as presentation text.
