#!/usr/bin/env python3
"""Check the plugin manifests, or set one version in all three.

python3 scripts/version.py          check, then print the version
python3 scripts/version.py 0.2.0    set the version, then check
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "cracked-skills"
MANIFESTS = [
    ROOT / directory / "plugin.json"
    for directory in (".claude-plugin", ".codex-plugin", ".antigravity-plugin")
]
MARKETPLACES = [
    ROOT / ".claude-plugin/marketplace.json",
    ROOT / ".agents/plugins/marketplace.json",
]
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def set_version(version):
    if not SEMVER.fullmatch(version):
        sys.exit(f"error: expected MAJOR.MINOR.PATCH, got {version}")
    for path in MANIFESTS:
        data = load(path)
        data["version"] = version
        path.write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )


def check():
    errors = []
    versions = {}
    for path in MANIFESTS:
        data = load(path)
        versions[str(path.relative_to(ROOT))] = data.get("version")
        if data.get("name") != NAME:
            errors.append(f"{path.relative_to(ROOT)}: name must be {NAME}")
    if len(set(versions.values())) != 1:
        errors.append(f"versions differ: {versions}")
    version = next(iter(versions.values()))
    if not SEMVER.fullmatch(version or ""):
        errors.append(f"invalid version: {version}")

    for path in MARKETPLACES:
        if [plugin["name"] for plugin in load(path)["plugins"]] != [NAME]:
            errors.append(f"{path.relative_to(ROOT)}: must list only {NAME}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    skills = sorted(path.name for path in (ROOT / "skills").iterdir() if path.is_dir())
    for skill in skills:
        text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
        if f"\nname: {skill}\n" not in text:
            errors.append(f"{skill}: frontmatter name does not match its directory")
        if f"(skills/{skill}/SKILL.md)" not in readme:
            errors.append(f"{skill}: missing from the README table")

    if errors:
        sys.exit("\n".join(f"error: {error}" for error in errors))
    return version


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit(__doc__)
    if len(sys.argv) == 2:
        set_version(sys.argv[1])
    print(check())
