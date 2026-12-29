"""Human-readable and machine-readable report rendering."""
import json


def to_json(report: dict) -> str:
    return json.dumps(report, indent=2, ensure_ascii=False) + "\n"


def to_text(report: dict, color: bool = True) -> str:
    s = report["summary"]
    def paint(value: str, code: str) -> str:
        return f"\033[{code}m{value}\033[0m" if color else value
    score_color = "32" if s["score"] >= 85 else "33" if s["score"] >= 60 else "31"
    lines = [
        paint("DevPulse · Repository Health Report", "1;36"),
        f"Target: {report['root']}", "",
        f"Health score: {paint(str(s['score']) + '/100', score_color)}",
        f"Files: {s['files']}  Directories: {s['directories']}  Size: {s['total_bytes'] / 1024:.1f} KB",
        f"TODO/FIXME markers: {s['todo_markers']}  Possible secrets: {s['possible_secrets']}  Large files: {s['large_files']}", "",
        paint(f"Findings ({len(report['findings'])})", "1"),
    ]
    if not report["findings"]:
        lines.append(paint("  ✓ No findings from enabled checks.", "32"))
    for item in report["findings"]:
        color_code = {"high": "31", "warning": "33", "info": "36"}[item["severity"]]
        label = item["severity"].upper()
        location = f":{item['line']}" if "line" in item else ""
        lines.append(f"  {paint('[' + label + ']', color_code)} {item['path']}{location} — {item['message']}")
    lines += ["", "Note: secret detection is heuristic; review results manually."]
    return "\n".join(lines)
