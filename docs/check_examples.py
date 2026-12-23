#!/usr/bin/env python3
"""Compare the tables and code blocks of the docs with the source files."""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "ovos_solver_failure_plugin"
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]

failures = []
compared = 0


def check(ok, what):
    global compared
    compared += 1
    if not ok:
        failures.append(what)


locales = {d.name: [ln for ln in (d / "no_brain.dialog").read_text(encoding="utf-8").split("\n")
                    if ln.strip() and not ln.startswith("#")]
           for d in (PKG / "locale").iterdir() if d.is_dir()}

project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
[(entry_name, target)] = project["entry-points"]["opm.agents.chat"].items()
class_name = target.split(":")[1]

tree = ast.parse((PKG / "__init__.py").read_text(encoding="utf-8"))
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == class_name)
methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
args = methods["continue_chat"].args
names = [a.arg for a in args.args[1:]]
defaults = [None] * (len(names) - len(args.defaults)) + list(args.defaults)
signature = ", ".join(
    n if d is None else f"{n}={ast.unparse(d).replace(chr(39), chr(34))}"
    for n, d in zip(names, defaults))
fallback = next(n.value for n in ast.walk(methods["_lines"])
                if isinstance(n, ast.Return) and isinstance(n.value, ast.List))
fallback = fallback.elts[0].value

text = {p: p.read_text(encoding="utf-8") for p in PAGES}
readme = text[ROOT / "README.md"]
languages = text[ROOT / "docs" / "languages.md"]
python = text[ROOT / "docs" / "python.md"]

check(f"`{entry_name}` in the `opm.agents.chat` entry point group" in readme, "README entry point")
check(f"continue_chat({signature})" in python, f"python.md signature is not continue_chat({signature})")
check(f"the reply is `{fallback}`" in languages, f"languages.md fallback is not {fallback}")

rows = re.findall(r"^\| ([a-z]{2,3}(?:-[A-Z]{2})?) \| ([^|]+) \| ?([^|]*?) ?\|$", languages, re.M)
expected = LEADERS + sorted(set(locales) - set(LEADERS))
check([r[0] for r in rows] == expected, f"languages.md rows are not {expected}")
for lang, count, first in rows:
    lines = locales.get(lang)
    want = (str(len(lines)), lines[0]) if lines else ("not supported", "")
    check((count, first) == want, f"languages.md row {lang}: {(count, first)} != {want}")

shipped = [x for x in expected if x in locales]
listed = ", ".join(f"`{x}`" for x in shipped[:-1]) + f" and `{shipped[-1]}`"
check(f"lines for {listed}." in readme, f"README language list is not {listed}")
check(f"reply lines in {len(locales)} languages" in text[ROOT / "docs" / "index.md"],
      f"index.md language count is not {len(locales)}")

for page, body in text.items():
    rel = page.relative_to(ROOT)
    for lang, block in re.findall(r"<!-- dialog: (\S+) -->\n```text\n(.*?)\n```", body, re.S):
        check(block.split("\n") == locales[lang], f"{rel}: the {lang} lines differ from the dialog file")
    for block in re.findall(r"```json\n(.*?)\n```", body, re.S):
        handlers = json.loads(block)["handlers"]
        check(handlers[-1] == entry_name, f"{rel}: the last handler is {handlers[-1]}")
    for name in re.findall(r'load_chat_plugin\("([^"]+)"\)', body):
        check(name == entry_name, f"{rel}: load_chat_plugin({name})")
    for name in re.findall(r"^from ovos_solver_failure_plugin import (\w+)", body, re.M):
        check(name == class_name, f"{rel}: import of {name}")

for failure in failures:
    print("FAIL", failure)
print(f"compared: {compared}, failed: {len(failures)}")
sys.exit(1 if failures else 0)
