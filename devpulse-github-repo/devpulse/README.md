# DevPulse

<p align="center">
  <img src="assets/logo.svg" alt="DevPulse logo" width="120" />
</p>

<h3 align="center">A pulse check for your codebase.</h3>

<p align="center">
  <strong>Fast, dependency-free repository health checks from your terminal.</strong>
</p>

<p align="center">
  <img alt="Python 3.9+" src="https://img.shields.io/badge/python-3.9%2B-3776AB?logo=python&logoColor=white" />
  <img alt="MIT License" src="https://img.shields.io/badge/license-MIT-green.svg" />
  <img alt="Tests" src="https://img.shields.io/badge/tests-pytest-blue" />
  <img alt="No runtime dependencies" src="https://img.shields.io/badge/runtime%20deps-none-brightgreen" />
</p>

DevPulse scans a local project and produces a readable health report. It looks for maintenance signals, missing project essentials, unusually large files, and patterns that may indicate accidentally committed credentials.

> **Important:** DevPulse is a lightweight hygiene assistant, not a security product. Secret matching is heuristic and can produce false positives or miss real credentials. Never treat a clean report as proof that a repository is secure.

## Features

- **Repository overview** — file counts, directory counts, total size, and extension breakdown.
- **Maintenance markers** — find `TODO`, `FIXME`, `XXX`, and `HACK` comments with line numbers.
- **Possible secret detection** — flag a few common credential patterns for manual review.
- **Large-file warnings** — configurable threshold to highlight files that may not belong in source control.
- **Project essentials** — check for `README.md`, `LICENSE`, `.gitignore`, and common project manifests.
- **Multiple output formats** — human-friendly terminal output or machine-readable JSON.
- **CI-friendly exit codes** — optionally fail a workflow when findings meet a severity threshold.
- **No runtime dependencies** — built with the Python standard library.

## Quick start

### Requirements

- Python 3.9 or newer
- Windows, macOS, or Linux

### Install from source

```bash
git clone https://github.com/YOUR_USERNAME/devpulse.git
cd devpulse
python -m venv .venv
```

Activate the environment:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Install the package:

```bash
python -m pip install .
```

### Run it

```bash
devpulse .
devpulse ./my-project
devpulse . --format json
devpulse . --format json --output report.json
devpulse . --max-file-kb 250
```

If you do not want to install it, run directly from the repository:

```bash
python -m devpulse.cli .
```

## CLI reference

| Option | Description | Default |
| --- | --- | --- |
| `path` | Directory to inspect | `.` |
| `--format text\|json` | Output format | `text` |
| `--output`, `-o` | Save report to a file | stdout |
| `--max-file-kb N` | Large-file warning threshold | `500` |
| `--fail-on never\|info\|warning\|high` | Return exit code 1 when matching findings exist | `never` |
| `--version` | Print version | — |
| `--help` | Show help | — |

Exit codes:

- `0` — scan completed and no configured failure threshold was reached.
- `1` — scan completed, but `--fail-on` threshold was reached.
- `2` — invalid arguments, unreadable target, or report write error.

## Example output

```text
DevPulse · Repository Health Report
Target: /work/sample-app

Health score: 82/100
Files: 34  Directories: 6  Size: 128.4 KB
TODO/FIXME markers: 3  Possible secrets: 0  Large files: 1

Findings (5)
  [WARNING] assets/archive.zip — File is 812.2 KB (limit: 500 KB).
  [INFO] src/app.py:18 — TODO marker on line 18.
  [INFO] README.md — ...

Note: secret detection is heuristic; review results manually.
```

The score is a simple prioritization signal, not a standardized quality metric. It deducts points for findings and is not a substitute for tests, code review, or security scanning.

## GitHub Actions

A workflow is included at `.github/workflows/quality.yml`. It installs DevPulse, runs the unit tests, and scans the repository. You can adjust its `--fail-on` threshold to suit your project. The default workflow uses `warning`, so missing project essentials and large files can fail CI.

## What gets scanned?

DevPulse skips common generated and dependency directories such as `.git`, `.venv`, `node_modules`, `__pycache__`, `dist`, and `build`. It reads text files up to 2 MB for marker and credential-pattern checks. It does not upload files or make network requests.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

Contributions are welcome. Please open an issue before large changes so the scope can be discussed. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Roadmap

- TOML configuration file support
- Additional language-aware checks
- SARIF export for code-scanning integrations
- Baseline files to ignore known findings
- Optional Git metadata checks

## License

DevPulse is released under the [MIT License](LICENSE).
