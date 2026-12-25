#!/usr/bin/env python3
"""Compare the README and docs/ with ovos_i2c_detection/__init__.py, without an import."""
import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGE = "ovos_i2c_detection"

tree = ast.parse((ROOT / PACKAGE / "__init__.py").read_text(encoding="utf-8"))
functions = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
probes, combined, serial_args = {}, {}, None
for name, node in functions.items():
    strings = [n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)]
    command = next((m for s in strings if (m := re.match(r"i2cdetect -y -a 1 (0x\w\w) \1 ", s))), None)
    if command:
        probes[name] = command.group(1)
        continue
    calls = [n for n in ast.walk(node) if isinstance(n, ast.Call)]
    calls.sort(key=lambda n: (n.lineno, n.col_offset))
    combined[name] = [c.func.id for c in calls if isinstance(c.func, ast.Name) and c.func.id in functions]
    for call in calls:
        if isinstance(call.func, ast.Attribute) and call.func.attr == "Serial":
            port, baud = (a.value for a in call.args)
            serial_args = (port, baud, call.keywords[0].value.value)

page = (ROOT / "docs" / "functions.md").read_text(encoding="utf-8")


def rows(title):
    section = page.split(f"## {title}\n", 1)[1].split("\n## ", 1)[0]
    lines = [line for line in section.splitlines() if line.startswith("| `")]
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in lines]


errors = []
table_probes = {r[0].strip("`"): r[1].strip("`") for r in rows("I2C probes")}
if table_probes != probes:
    errors.append(f"I2C probes: code {probes}, page {table_probes}")
table_combined = {r[0].strip("`"): re.findall(r"`(\w+)`", r[1]) for r in rows("Combined checks")}
if table_combined != combined:
    errors.append(f"Combined checks: code {combined}, page {table_combined}")

port, baud, timeout = serial_args
for text in (f"`{port}` at {baud} baud", f"timeout of {timeout} seconds"):
    if text not in page:
        errors.append(f"functions.md does not say: {text}")

pages = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
imported = 0
for path in pages:
    text = path.read_text(encoding="utf-8")
    for block in re.findall(r"^```python\n(.*?)^```", text, re.S | re.M):
        for node in ast.walk(ast.parse(block)):
            if isinstance(node, ast.ImportFrom) and node.module == PACKAGE:
                for alias in node.names:
                    imported += 1
                    if alias.name not in functions:
                        errors.append(f"{path.name}: the package has no function {alias.name}")
    for name, address in re.findall(r"i2cdetect -y -a 1 (0x\w\w) (0x\w\w)", text):
        if name != address or address not in probes.values():
            errors.append(f"{path.name}: no probe runs i2cdetect for {name} {address}")

print(f"compared {len(probes)} probes, {len(combined)} combined checks, "
      f"{imported} imported names in {len(pages)} pages")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
