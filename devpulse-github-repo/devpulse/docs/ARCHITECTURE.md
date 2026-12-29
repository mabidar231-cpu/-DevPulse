# Architecture

DevPulse is intentionally small and uses only the Python standard library at runtime.

```text
CLI arguments
     |
     v
inspect_repository() ----> filesystem traversal
     |                         |
     |                         +--> file metadata and text heuristics
     v
structured report (dict)
     |
     +--> text renderer
     +--> JSON renderer
```

## Modules

- `checks.py` walks the target tree, applies checks, and returns structured findings.
- `report.py` renders reports as text or JSON.
- `cli.py` parses arguments, handles errors, writes output, and applies CI exit thresholds.

## Design notes

- The scanner is read-only: it never edits the target repository.
- Common dependency and generated directories are excluded.
- Binary or unreadable files are skipped for text checks.
- The report schema is intentionally simple so other integrations can consume JSON output.
- Secret patterns are intentionally few and conservative; this reduces noise but also limits coverage.
