#!/usr/bin/env python3
"""Identify saved KiCad inputs, including recursively referenced schematic sheets."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


def expressions(text):
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()"]+', text)
    stack = []
    result = []
    for token in tokens:
        if token == "(":
            item = []
            (stack[-1] if stack else result).append(item)
            stack.append(item)
        elif token == ")":
            if not stack:
                raise ValueError("unexpected closing parenthesis")
            stack.pop()
        else:
            if not stack:
                raise ValueError("token outside expression")
            stack[-1].append(json.loads(token) if token.startswith('"') else token)
    if stack or len(result) != 1:
        raise ValueError("incomplete KiCad expression")
    return result[0]


def manifest(source):
    root = source.resolve(strict=True)
    files = set()

    def visit(path):
        path = path.resolve(strict=True)
        if path in files:
            return
        files.add(path)
        if path.suffix != ".kicad_sch":
            return
        document = expressions(path.read_text())
        if not document or document[0] != "kicad_sch":
            raise ValueError(f"not a KiCad schematic: {path}")
        for sheet in document[1:]:
            if not isinstance(sheet, list) or not sheet or sheet[0] != "sheet":
                continue
            names = [prop[2] for prop in sheet[1:]
                     if isinstance(prop, list) and len(prop) >= 3
                     and prop[0] == "property" and prop[1].lower() == "sheetfile"]
            if len(names) != 1:
                raise ValueError(f"missing or ambiguous Sheetfile in {path}")
            name = os.path.expandvars(names[0].replace("${KIPRJMOD}", str(root.parent)))
            if "${" in name:
                raise ValueError(f"unresolved sheet variable: {name}")
            visit(path.parent / name)

    visit(root)
    project = root.with_suffix(".kicad_pro")
    if project.is_file():
        files.add(project)
    entries = [{"path": os.path.relpath(path, root.parent),
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
               for path in sorted(files)]
    digest = hashlib.sha256(json.dumps(entries, sort_keys=True).encode()).hexdigest()[:12]
    try:
        revision = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=root.parent,
            stderr=subprocess.DEVNULL, text=True).strip()
        dirty = False
        for path in sorted(files):
            tracked = subprocess.run(["git", "ls-files", "--error-unmatch", str(path)],
                                     cwd=root.parent, capture_output=True).returncode == 0
            status = subprocess.check_output(["git", "status", "--porcelain", "--", str(path)],
                                             cwd=root.parent, text=True)
            dirty |= not tracked or bool(status)
        version = f"{revision}{'-dirty' if dirty else ''}-tree-{digest}"
    except (subprocess.CalledProcessError, FileNotFoundError):
        version = f"tree-{digest}"
    return {"version": version, "root": str(root), "inputs": entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", action="store_true")
    parser.add_argument("source", type=Path)
    args = parser.parse_args()
    try:
        data = manifest(args.source)
    except (OSError, ValueError) as error:
        parser.exit(1, f"design_version: {error}\n")
    print(json.dumps(data, indent=2) if args.manifest else data["version"])


if __name__ == "__main__":
    main()
