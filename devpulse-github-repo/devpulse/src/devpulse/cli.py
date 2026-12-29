"""Command-line interface for DevPulse."""
import argparse
import sys
from pathlib import Path

from . import __version__
from .checks import inspect_repository
from .report import to_json, to_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="devpulse", description="Analyze repository health and surface maintenance signals.")
    parser.add_argument("path", nargs="?", default=".", help="Repository directory (default: current directory)")
    parser.add_argument("--format", choices=("text", "json"), default="text", help="Report format")
    parser.add_argument("--output", "-o", help="Write report to a file instead of stdout")
    parser.add_argument("--max-file-kb", type=int, default=500, help="Warn for files larger than this size (default: 500)")
    parser.add_argument("--fail-on", choices=("never", "info", "warning", "high"), default="never", help="Exit non-zero when findings at this severity or above exist")
    parser.add_argument("--version", action="version", version=f"DevPulse {__version__}")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.max_file_kb < 1:
        print("error: --max-file-kb must be at least 1", file=sys.stderr)
        return 2
    try:
        report = inspect_repository(Path(args.path), args.max_file_kb)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    output = to_json(report) if args.format == "json" else to_text(report, color=sys.stdout.isatty() and not args.output)
    if args.output:
        try:
            Path(args.output).write_text(output, encoding="utf-8")
        except OSError as exc:
            print(f"error: cannot write report: {exc}", file=sys.stderr)
            return 2
        print(f"Report written to {args.output}")
    else:
        print(output, end="")
    if args.fail_on != "never":
        levels = {"info": 1, "warning": 2, "high": 3}
        if any(levels[f["severity"]] >= levels[args.fail_on] for f in report["findings"]):
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
