# Contributing

Thanks for considering a contribution to DevPulse!

## Getting started

1. Fork the repository and create a feature branch.
2. Create a virtual environment and install development dependencies:
   `python -m pip install -e ".[dev]"`
3. Make a focused change and add or update tests.
4. Run `pytest` and `ruff check .` before opening a pull request.

## Pull requests

- Explain the problem and why the change is useful.
- Keep the CLI backward-compatible where practical.
- Avoid adding runtime dependencies without a clear reason.
- Never include real credentials, private data, or generated build artifacts.

## Reporting bugs

Include your operating system, Python version, command used, expected behavior, and actual behavior. Remove secrets and personal information from logs before sharing them.
