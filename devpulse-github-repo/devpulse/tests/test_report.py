from devpulse.report import to_json, to_text


def sample():
    return {"root": "/tmp/demo", "summary": {"score": 100, "files": 1, "directories": 0, "total_bytes": 20, "todo_markers": 0, "possible_secrets": 0, "large_files": 0}, "findings": [], "extensions": {".py": 1}}


def test_json_report_is_valid_json():
    import json
    assert json.loads(to_json(sample()))["summary"]["score"] == 100


def test_text_report_contains_score():
    assert "100/100" in to_text(sample(), color=False)
