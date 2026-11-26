"""Counts the languages, lines of code, database tables and API endpoints of Clinora.

Usage:  python3 count_stats.py ../clinora        (path to a copy of github.com/urstrulyrammukesh/clinora)
Writes: stats.json, API.md, DATABASE.md, TIMELINE.md  (and prints a summary)
No extra packages needed.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1] if len(sys.argv) > 1 else "../clinora").resolve()
here = Path(__file__).resolve().parent


def lines(path):
    return sum(1 for _ in open(path, encoding="utf-8", errors="ignore"))


def many(paths):
    return sum(lines(p) for p in paths)


server = repo / "server.py"
page = (repo / "index.html").read_text(encoding="utf-8")
css = sum(s.count("\n") + 1 for s in re.findall(r"<style[^>]*>(.*?)</style>", page, re.S))
js_inline = sum(s.count("\n") + 1 for s in re.findall(r"<script(?![^>]*src)(?![^>]*ld\+json)[^>]*>(.*?)</script>", page, re.S))
html_page = page.count("\n") + 1 - css - js_inline
src = server.read_text(encoding="utf-8")
sql_statements = len(re.findall(r'\b(?:SELECT|INSERT|UPDATE|DELETE|CREATE TABLE|ALTER TABLE)\b', src))
tables = sorted(set(re.findall(r"CREATE TABLE IF NOT EXISTS (\w+)", src)))
endpoints = sorted(set(re.findall(r'"(/api/[A-Za-z0-9/_-]+)"', src)))
pages = sorted(set(re.findall(r'r"(/(?:doctor|rx|queue|api/m/records/file)[^"]*)"', src)))

langs = {
    "Python (server)": lines(server),
    "Python (tests)": many(sorted((repo / "tests").glob("*.py"))),
    "JavaScript": js_inline + many([repo / "i18n.js", repo / "sw.js"]),
    "CSS": css,
    "HTML": html_page + many(sorted((repo / "legal").glob("*.html"))),
    "Markdown (docs)": many(sorted((repo / "docs").rglob("*.md")) + [repo / "README.md"]),
    "YAML / JSON (config)": many([p for p in [repo / "render.yaml", repo / "manifest.json", repo / ".github/workflows/tests.yml"] if p.exists()]),
}
code_langs = ["Python (server)", "Python (tests)", "JavaScript", "CSS", "HTML"]
git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True).stdout
commits = [l.split("|", 1) for l in git("log", "--reverse", "--format=%ad|%s", "--date=short").strip().splitlines()]
tests = len(re.findall(r"^def test_", "".join((repo / "tests" / f.name).read_text() for f in (repo / "tests").glob("test_*.py")), re.M))

stats = {
    "lines_by_language": langs,
    "code_lines": sum(langs[k] for k in code_langs),
    "all_lines": sum(langs.values()),
    "characters_of_code": sum(len(p.read_text(encoding="utf-8", errors="ignore")) for p in [server, repo / "index.html", repo / "i18n.js", repo / "sw.js"]),
    "database_tables": len(tables),
    "sql_statements_in_server": sql_statements,
    "api_endpoints": len(endpoints),
    "automated_test_groups": tests,
    "commits": len(commits),
    "first_commit": commits[0][0] if commits else None,
    "last_commit": commits[-1][0] if commits else None,
    "python_functions": len(re.findall(r"^def \w+", src, re.M)),
    "javascript_functions": len(re.findall(r"\bfunction \w+|\bconst \w+=\s*(?:async\s*)?\(", page)),
}
(here / "stats.json").write_text(json.dumps(stats, indent=2) + "\n")

groups = {}
for e in endpoints:
    parts = e.split("/")
    key = "/".join(parts[:4]) if parts[2] == "m" else "/".join(parts[:3])
    groups.setdefault(key, []).append(e)
api = ["# Clinora API endpoints", "", f"{len(endpoints)} endpoints, found in `server.py`. `/api/m/...` = patient & doctor accounts; others = clinic staff, payments, AI and public.", ""]
for k in sorted(groups):
    api.append(f"- **{k}**: " + ", ".join(f"`{e}`" for e in groups[k]))
api += ["", "Server-rendered pages: " + ", ".join(f"`{p}`" for p in pages)]
(here / "API.md").write_text("\n".join(api) + "\n")

db = ["# Clinora database (SQLite)", "", f"{len(tables)} tables:", ""]
db += [f"- `{t}`" for t in tables]
(here / "DATABASE.md").write_text("\n".join(db) + "\n")

tl = ["# Build timeline", "", f"{len(commits)} commits from {stats['first_commit']} to {stats['last_commit']} (from `git log`).", "", "| Date | What was added |", "|---|---|"]
tl += [f"| {d} | {m.replace('|', '/')} |" for d, m in commits]
(here / "TIMELINE.md").write_text("\n".join(tl) + "\n")

print(json.dumps(stats, indent=2))
