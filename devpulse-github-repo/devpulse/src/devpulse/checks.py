"""Repository inspection checks. Heuristics are intentionally conservative."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache", "dist", "build"}
SECRET_PATTERNS = [
    ("Private key block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("AWS access key pattern", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Generic token assignment", re.compile(r"(?i)\b(?:api[_-]?key|access[_-]?token|secret[_-]?key)\s*[:=]\s*['\"]?[A-Za-z0-9_\-/+=]{16,}")),
]
TODO_RE = re.compile(r"\b(TODO|FIXME|XXX|HACK)\b", re.IGNORECASE)


def iter_files(root: Path) -> Iterable[Path]:
    """Yield files below root, skipping common generated/vendor directories."""
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file():
            yield path


def inspect_repository(root: Path, max_file_kb: int = 500) -> dict:
    """Return a stable report dictionary for a repository."""
    root = root.resolve()
    if not root.exists() or not root.is_dir():
        raise ValueError(f"Not a directory: {root}")

    files = list(iter_files(root))
    findings: list[dict] = []
    counts = {"files": len(files), "directories": sum(1 for p in root.rglob("*") if p.is_dir() and not any(x in SKIP_DIRS for x in p.parts)), "total_bytes": 0}
    extensions: dict[str, int] = {}
    todo_count = 0
    secret_count = 0
    large_count = 0

    for path in files:
        try:
            size = path.stat().st_size
        except OSError:
            continue
        counts["total_bytes"] += size
        ext = path.suffix.lower() or "[no extension]"
        extensions[ext] = extensions.get(ext, 0) + 1
        rel = path.relative_to(root).as_posix()
        if size > max_file_kb * 1024:
            large_count += 1
            findings.append(_finding("warning", "large-file", rel, f"File is {size / 1024:.1f} KB (limit: {max_file_kb} KB)."))
        if size > 2_000_000:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for line_no, line in enumerate(content.splitlines(), 1):
            if TODO_RE.search(line):
                todo_count += 1
                marker = TODO_RE.search(line).group(1).upper()
                findings.append(_finding("info", "unfinished-work", rel, f"{marker} marker on line {line_no}.", line=line_no))
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    secret_count += 1
                    findings.append(_finding("high", "possible-secret", rel, f"Possible {label.lower()} on line {line_no}; verify and rotate if real.", line=line_no))
                    break

    expected = {
        "README.md": "Add a README.md explaining the project and how to use it.",
        "LICENSE": "Add a LICENSE file to clarify reuse permissions.",
        ".gitignore": "Add a .gitignore to avoid committing generated files and secrets.",
    }
    for filename, message in expected.items():
        if not (root / filename).exists():
            findings.append(_finding("warning", "missing-project-file", filename, message))

    if not any((root / name).exists() for name in ("pyproject.toml", "package.json", "Cargo.toml", "go.mod", "pom.xml", "build.gradle")):
        findings.append(_finding("info", "missing-manifest", ".", "No common project manifest was found."))

    severity_order = {"high": 0, "warning": 1, "info": 2}
    findings.sort(key=lambda item: (severity_order[item["severity"]], item["path"], item.get("line", 0)))
    score = max(0, 100 - sum({"high": 18, "warning": 7, "info": 1}[f["severity"]] for f in findings))
    return {
        "tool": "DevPulse", "version": "1.0.0", "root": str(root),
        "summary": {**counts, "todo_markers": todo_count, "possible_secrets": secret_count, "large_files": large_count, "score": score},
        "extensions": dict(sorted(extensions.items(), key=lambda item: (-item[1], item[0]))),
        "findings": findings,
    }


def _finding(severity: str, code: str, path: str, message: str, **extra) -> dict:
    return {"severity": severity, "code": code, "path": path, "message": message, **extra}
