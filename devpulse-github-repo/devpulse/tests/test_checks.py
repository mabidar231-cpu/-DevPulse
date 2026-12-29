from pathlib import Path

from devpulse.checks import inspect_repository


def test_reports_missing_project_files(tmp_path: Path):
    report = inspect_repository(tmp_path)
    codes = {finding["code"] for finding in report["findings"]}
    assert "missing-project-file" in codes
    assert report["summary"]["files"] == 0


def test_detects_todo_and_possible_secret(tmp_path: Path):
    (tmp_path / "README.md").write_text("# Example\n", encoding="utf-8")
    (tmp_path / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (tmp_path / ".gitignore").write_text(".venv/\n", encoding="utf-8")
    (tmp_path / "app.py").write_text("# TODO: finish this\napi_key = 'abcdefghijklmnop1234'\n", encoding="utf-8")
    report = inspect_repository(tmp_path)
    codes = {finding["code"] for finding in report["findings"]}
    assert "unfinished-work" in codes
    assert "possible-secret" in codes
    assert report["summary"]["todo_markers"] == 1


def test_skips_vendor_directories(tmp_path: Path):
    vendor = tmp_path / "node_modules"
    vendor.mkdir()
    (vendor / "noise.js").write_text("TODO", encoding="utf-8")
    report = inspect_repository(tmp_path)
    assert report["summary"]["files"] == 0
