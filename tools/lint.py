#!/usr/bin/env python3
"""Check the project records for the rules AGENTS.md asks for.

  tools/lint.py [workspace-root]     exit 1 on errors, 0 on warnings only

Errors   state.md over 40 lines; broken relative links; checklist `pass` without a link;
         `issue` without an F-###; `not applicable` without a reason; `verified` finding
         without fix evidence; "Up next" task IDs missing from the task table.
Warnings checklist still `not checked` although a check record names that ID; checklist
         "Design version reviewed: none yet" while rows are filled; squashed text such as
         "Updated2026-10-19" or "Active:design" (handoffs must stay readable).
"""

import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
RECORDS = [*sorted((ROOT / "project").glob("*.md")), *sorted((ROOT / "reviews").glob("*.md"))]
CHECKLISTS = {"S": "reviews/schematic.md", "P": "reviews/pcb.md", "B": "reviews/bring-up.md"}
STATE_MAX = 40
errors, warnings = [], []


def err(f, n, msg): errors.append(f"{f.relative_to(ROOT)}:{n}: {msg}")
def warn(f, n, msg): warnings.append(f"{f.relative_to(ROOT)}:{n}: {msg}")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def strip_code(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    return re.sub(r"\]\([^)]*\)", "]", text)          # link targets


LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
SQUASHED = [re.compile(r"\b[A-Z]?[a-z]{3,}\d{3,}\b"),   # Updated2026, Backups20261021 (part numbers are upper case)
            re.compile(r"(?<![:/])\b[a-z]{4,}:[A-Za-z](?![A-Za-z]*_)"),  # Active:design (not http:, not lib:Sym_Name)
            re.compile(r"\b\d{2,}[a-z]{4,}\b")]        # 16jacks
SQUASHED_OK = {"sha256", "md5", "utf8", "base64"}

# --- state.md length ---------------------------------------------------------
state = ROOT / "project/state.md"
if state.is_file():
    n = len(state.read_text().splitlines())
    if n > STATE_MAX:
        err(state, n, f"state.md is {n} lines; limit {STATE_MAX} (move history to reviews/evidence/, keep a handoff)")

# --- links, squashed text ----------------------------------------------------
for f in RECORDS:
    if not f.is_file():
        continue
    text = f.read_text()
    for i, line in enumerate(text.splitlines(), 1):
        for target in LINK.findall(line):
            if re.match(r"[a-z]+://|mailto:", target):
                continue
            if not (f.parent / target).exists():
                err(f, i, f"broken link {target}")
    for i, line in enumerate(strip_code(text).splitlines(), 1):
        if line.startswith("|") and line.count("|") > 6 and re.search(r"\| *(F|D|T|Q)-\d{3}", line):
            pass  # table rows are checked for squashed text too; nothing to skip
        for rx in SQUASHED:
            m = rx.search(line)
            if m and m.group(0).lower() not in SQUASHED_OK:
                warn(f, i, f"squashed text {m.group(0)!r}; write words with spaces")
                break

# --- checklists ----------------------------------------------------------------
check_ids_with_evidence = set()
for rec in (ROOT / "reviews/evidence").rglob("*.md"):
    if rec.name == "README.md":
        continue
    check_ids_with_evidence |= set(re.findall(r"\b([SPB]-\d{2})\b", rec.read_text()))

for prefix, rel in CHECKLISTS.items():
    f = ROOT / rel
    if not f.is_file():
        continue
    lines = f.read_text().splitlines()
    filled = False
    for i, line in enumerate(lines, 1):
        c = cells(line)
        if len(c) < 4 or not re.fullmatch(rf"{prefix}-\d{{2}}[a-z]?", c[0]):
            continue
        cid, status, note = c[0], c[2], c[3]
        if status != "not checked":
            filled = True
        if status == "pass" and "](" not in note:
            err(f, i, f"{cid} pass without an evidence link")
        elif status == "issue" and not re.search(r"F-\d{3}", note):
            err(f, i, f"{cid} issue without a finding F-###")
        elif status == "not applicable" and len(note) < 4:
            err(f, i, f"{cid} not applicable without a reason")
        elif status == "not checked" and cid in check_ids_with_evidence:
            warn(f, i, f"{cid} still 'not checked' but a check record names it")
        elif status not in ("not checked", "pass", "issue", "not applicable"):
            err(f, i, f"{cid} unknown status {status!r}")
    if filled and any(re.search(r"Design version reviewed:\s*_none yet_", l) for l in lines):
        warn(f, 0, "rows are filled but 'Design version reviewed' still says none yet")

# --- findings ------------------------------------------------------------------
f = ROOT / "reviews/findings.md"
if f.is_file():
    for i, line in enumerate(f.read_text().splitlines(), 1):
        c = cells(line)
        if len(c) >= 8 and re.fullmatch(r"F-\d{3}", c[0]):
            if c[6].startswith("verified") and "](" not in c[7] and "evidence/" not in c[7]:
                err(f, i, f"{c[0]} verified without fix-verification evidence")
            if c[6].startswith("fixed") and "unverified" not in c[6]:
                warn(f, i, f"{c[0]} status 'fixed' should be 'fixed (unverified)' or 'verified'")

# --- tasks ---------------------------------------------------------------------
f = ROOT / "project/tasks.md"
if f.is_file():
    text = f.read_text()
    table_ids = set(re.findall(r"^\| *(T-\d{3})", text, flags=re.M))
    up_next = text.split("## All tasks")[0]
    for i, line in enumerate(up_next.splitlines(), 1):
        for tid in re.findall(r"\b(T-\d{3})\b", line):
            if tid not in table_ids:
                err(f, i, f"{tid} in 'Up next' but not in the task table")

# --- report --------------------------------------------------------------------
for e in errors:
    print("ERROR  ", e)
for w in warnings:
    print("WARN   ", w)
print(f"lint: {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
