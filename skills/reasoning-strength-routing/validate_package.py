#!/usr/bin/env python3
# Copyright 2026 Sean Liu
# SPDX-License-Identifier: Apache-2.0
"""Offline consistency checks only; this does not test model behavior or authenticity."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

RUNTIME = {
    "SKILL.md",
    "references/classification-and-joint-selection.md",
    "references/operating-route-profiles.md",
    "references/active-route-sufficiency.md",
    "references/continuity-and-integrity.md",
    "references/runtime-projection-and-capacity.md",
}
SUPPORT = {"README.md", "NOTICE", "LICENSE", "examples/standalone.md", "validate_package.py"}
LICENSE_SHA256 = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\n]+)\)")


def headings(text: str) -> set[str]:
    """Resolve ordinary ATX-heading anchors used by this package."""
    result: set[str] = set()
    counts: dict[str, int] = {}
    fenced = False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if fenced or not re.match(r"^#{1,6} ", line):
            continue
        title = re.sub(r"^#{1,6}\s+", "", line).strip().rstrip("#").strip()
        title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title)
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        counts[slug] = count + 1
        result.add(slug if not count else f"{slug}-{count}")
    return result


def validate(root: Path) -> tuple[int, int]:
    root = root.resolve()
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    version = "0.23.5"
    if (manifest.get("semantic_version") != version
            or manifest.get("public_projection") != 1
            or manifest.get("package_version") != f"{version}+public.1"):
        raise ValueError("unexpected package version")
    files = manifest.get("files")
    if not isinstance(files, dict) or set(files) != RUNTIME | SUPPORT:
        raise ValueError("manifest must list exactly the six runtime and five support files")
    actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() or p.is_symlink()}
    if actual != set(files) | {"manifest.json"}:
        raise ValueError(f"file inventory mismatch: {sorted(actual ^ (set(files) | {'manifest.json'}))}")
    texts: dict[str, str] = {}
    for relative, expected in files.items():
        path = PurePosixPath(relative)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError(f"unsafe manifest path: {relative}")
        target = root / relative
        if target.is_symlink() or not target.is_file() or not target.resolve().is_relative_to(root):
            raise ValueError(f"invalid package member: {relative}")
        data = target.read_bytes()
        if len(data) != expected["bytes"] or hashlib.sha256(data).hexdigest() != expected["sha256"]:
            raise ValueError(f"digest or byte count mismatch: {relative}")
        texts[relative] = data.decode("utf-8")
    front = texts["SKILL.md"]
    if not front.startswith("---\nname: reasoning-strength-routing\n") or not re.search(r"^---$", front[4:], re.M):
        raise ValueError("invalid Skill frontmatter")
    if f"Current semantic version: `{version}`." not in front:
        raise ValueError("semantic version mismatch")
    if hashlib.sha256((root / "LICENSE").read_bytes()).hexdigest() != LICENSE_SHA256:
        raise ValueError("standard Apache-2.0 license bytes changed")
    if manifest["package_version"] not in texts["README.md"]:
        raise ValueError("README package version mismatch")
    if f"semantic version {version}," not in texts["NOTICE"] or "public projection 1," not in texts["NOTICE"]:
        raise ValueError("NOTICE version mismatch")
    if "Copyright 2026 Sean Liu" not in texts["NOTICE"]:
        raise ValueError("NOTICE attribution missing")
    links = 0
    for relative, text in texts.items():
        if not relative.endswith(".md"):
            continue
        for raw in LINK.findall(text):
            parsed = urlsplit(raw)
            if parsed.scheme or parsed.netloc:
                if parsed.scheme != "https":
                    raise ValueError(f"unexpected link scheme in {relative}: {raw}")
                continue  # No network request; external availability is not checked.
            target = ((root / relative).parent / unquote(parsed.path)).resolve() if parsed.path else root / relative
            if not target.is_relative_to(root) or target.is_symlink() or not target.is_file():
                raise ValueError(f"unresolved or escaping local link in {relative}: {raw}")
            if parsed.fragment:
                target_text = target.read_text(encoding="utf-8")
                if unquote(parsed.fragment) not in headings(target_text):
                    raise ValueError(f"unresolved heading in {relative}: {raw}")
            links += 1
    return len(files), links


if __name__ == "__main__":
    try:
        count, links = validate(Path(__file__).parent)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
    print(f"PASS: {count} hashed files, six runtime members, {links} local links; package consistency only.")
