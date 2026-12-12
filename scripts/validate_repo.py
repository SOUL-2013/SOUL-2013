"""Validate all SVGs, GitHub Actions YAML workflows, and Markdown local asset references."""

from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET
import yaml


def validate_svgs(repo_root: Path) -> list[str]:
    errors: list[str] = []
    svg_files = list((repo_root / "assets").glob("*.svg")) + list((repo_root / "dist").glob("*.svg"))
    if not svg_files:
        errors.append("No SVG files found in assets/ or dist/.")
        return errors

    for svg_path in sorted(svg_files):
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
            if not root.tag.endswith("svg"):
                errors.append(f"{svg_path}: Root tag is not <svg>.")
            raw = svg_path.read_text(encoding="utf-8")
            if "<script" in raw.lower() or "foreignobject" in raw.lower():
                errors.append(f"{svg_path}: Contains <script> or <foreignObject>, which GitHub strips.")
        except ET.ParseError as exc:
            errors.append(f"{svg_path}: XML parse error: {exc}")
    return errors


def validate_workflows(repo_root: Path) -> list[str]:
    errors: list[str] = []
    workflows_dir = repo_root / ".github" / "workflows"
    if not workflows_dir.exists():
        return ["Missing .github/workflows directory."]

    yml_files = list(workflows_dir.glob("*.yml")) + list(workflows_dir.glob("*.yaml"))
    if not yml_files:
        return ["No workflow YAML files found in .github/workflows."]

    for yml_path in sorted(yml_files):
        try:
            data = yaml.safe_load(yml_path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                errors.append(f"{yml_path}: Workflow root must be a YAML mapping.")
                continue
            # PyYAML parses unquoted 'on:' as boolean True in YAML 1.1
            if "on" not in data and True not in data:
                errors.append(f"{yml_path}: Missing 'on' trigger definition.")
            if "jobs" not in data:
                errors.append(f"{yml_path}: Missing 'jobs' definition.")
        except yaml.YAMLError as exc:
            errors.append(f"{yml_path}: YAML parse error: {exc}")
    return errors


def validate_markdown_links(repo_root: Path) -> list[str]:
    errors: list[str] = []
    pattern = re.compile(r'(?:src="|!\[[^\]]*\]\()(\./[^")\s]+)')
    for md_name in ("README.md", "README_ALT.md", "README_MINIMAL.md", "SETUP.md", "CONTRIBUTING.md"):
        md_path = repo_root / md_name
        if not md_path.exists():
            errors.append(f"Missing required file: {md_name}")
            continue
        content = md_path.read_text(encoding="utf-8")
        for match in pattern.finditer(content):
            rel_path = match.group(1).lstrip("./")
            target = repo_root / rel_path
            if not target.exists():
                errors.append(f"{md_name}: Broken local asset reference './{rel_path}'")
    return errors


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    all_errors = (
        validate_svgs(repo_root)
        + validate_workflows(repo_root)
        + validate_markdown_links(repo_root)
    )
    if all_errors:
        print("Validation failed with the following errors:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print("All SVGs, YAML workflows, and Markdown local asset references passed validation!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
