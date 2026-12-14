#!/usr/bin/env python3
"""Repository-wide validator for Agent Skills v1 specs, links, schemas, and hygiene."""

from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from pathlib import Path
from typing import List, Optional, Set

FORBIDDEN_PATTERNS = [
    ("em-dash character", re.compile("\u2014")),
    ("en-dash character", re.compile("\u2013")),
    ("restricted course reference (emil)", re.compile(r"\bemil\b", re.IGNORECASE)),
    ("restricted author reference (kowalski)", re.compile(r"kowalski", re.IGNORECASE)),
    ("restricted domain reference (aiforui)", re.compile(r"aiforui", re.IGNORECASE)),
    ("restricted tool reference (lapse)", re.compile(r"\blapse\b", re.IGNORECASE)),
    ("internal lint rule ID", re.compile(r"be-memory-oom-buffer", re.IGNORECASE)),
    ("local workstation home path", re.compile(r"/home/lutfi")),
    ("local mount path", re.compile(r"/run/media")),
    ("private client reference (siloam)", re.compile(r"\bsiloam\b", re.IGNORECASE)),
    ("private system reference (kairos)", re.compile(r"\bkairos\b", re.IGNORECASE)),
    ("private project reference (lunasin)", re.compile(r"\blunasin\b", re.IGNORECASE)),
    ("private site reference", re.compile(r"lutfizain\.my\.id", re.IGNORECASE)),
    ("internal brand term (8pillars)", re.compile(r"8pillars", re.IGNORECASE)),
    ("cliche phrase (gold standard)", re.compile(r"gold standard", re.IGNORECASE)),
]

JSON_HTML_DASH_ESCAPE_RE = re.compile(r"\\u201[34]|&#821[12];|&[mn]dash;", re.IGNORECASE)

TEXT_SUFFIXES = {".md", ".py", ".html", ".json", ".yml", ".yaml", ".txt", ".css", ".js"}


def parse_frontmatter_description(fm: str) -> str:
    lines = fm.splitlines()
    for idx, line in enumerate(lines):
        m = re.match(r"^description:\s*(.*)$", line)
        if not m:
            continue
        val = m.group(1).strip()
        if val in {">", "|", ">-", "|-"}:
            collected: List[str] = []
            for sub in lines[idx + 1 :]:
                if re.match(r"^[a-zA-Z0-9_-]+:\s*", sub):
                    break
                if sub.startswith((" ", "\t")):
                    collected.append(sub.strip())
                elif not sub.strip():
                    collected.append("")
                else:
                    break
            return " ".join(part for part in collected if part).strip()
        return val.strip("\"'")
    return ""


def check_skill_package(skill_dir: Path, errors: List[str]) -> None:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        errors.append(f"Missing SKILL.md in {skill_dir}")
        return

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) >= 500:
        errors.append(f"{skill_md}: {len(lines)} lines (must stay under 500)")

    fm_match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not fm_match:
        errors.append(f"{skill_md}: missing YAML frontmatter")
        return

    fm = fm_match.group(1)
    name_m = re.search(r"^name:\s*(.+)$", fm, re.MULTILINE)
    if not name_m:
        errors.append(f"{skill_md}: missing frontmatter 'name'")
    else:
        skill_name = name_m.group(1).strip().strip("\"'")
        if skill_name != skill_dir.name:
            errors.append(f"{skill_md}: name '{skill_name}' != folder '{skill_dir.name}'")
        if not re.fullmatch(r"[a-z0-9]([a-z0-9-]{0,62}[a-z0-9])?", skill_name):
            errors.append(f"{skill_md}: invalid kebab-case name '{skill_name}'")

    desc = parse_frontmatter_description(fm)
    if not desc:
        errors.append(f"{skill_md}: missing or empty frontmatter 'description'")
    elif len(desc) > 1024:
        errors.append(f"{skill_md}: description length {len(desc)} exceeds 1024 characters")

    if not re.search(r"^license:\s*\S+", fm, re.MULTILINE):
        errors.append(f"{skill_md}: missing frontmatter 'license'")

    # Check BOTH Markdown links [label](./...) and backticked `./...` relative paths
    seen_rel: Set[str] = set()
    for pat in (r"\]\((\./[^)#\s]+)\)", r"`(\./[^`\s]+)`"):
        for raw_rel in re.findall(pat, text):
            rel = raw_rel.rstrip(".,:;")
            if rel in seen_rel:
                continue
            seen_rel.add(rel)
            if "<" in rel or ">" in rel:
                continue
            parts = Path(rel).parts
            if len(parts) > 2:
                errors.append(f"{skill_md}: relative reference '{rel}' exceeds 1 directory depth")
                continue
            if "*" in rel:
                matches = glob.glob(str(skill_dir / rel))
                if not matches:
                    errors.append(f"{skill_md}: glob pattern '{rel}' matches 0 files")
                continue
            target = (skill_dir / rel).resolve()
            if not target.exists():
                errors.append(f"{skill_md}: broken relative reference '{rel}'")


def check_markdown_links(root: Path, md_file: Path, errors: List[str]) -> None:
    text = md_file.read_text(encoding="utf-8")
    in_skill_pkg = "skills" in md_file.relative_to(root).parts
    targets = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'<img\s+[^>]*src="([^"]+)"', text)
    for raw_target in targets:
        target = raw_target.split("#", 1)[0]
        if not target or target.startswith(("http://", "https://", "mailto:", "file://")):
            continue
        if in_skill_pkg and target.startswith(".."):
            errors.append(f"{md_file}: parent escape link '{raw_target}' breaks standalone skill installs")
            continue
        if target.startswith("<") or "SKILL_DIR" in target:
            continue
        resolved = (md_file.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{md_file}: broken relative link '{raw_target}'")


def check_json_contracts(root: Path, require_jsonschema: bool, errors: List[str]) -> None:
    contracts = [
        (
            "lz-software-factory-lite",
            "decision-contract.schema.json",
            "decision-data.example.json",
            "validate_decision_json",
            "validate_document",
        ),
    ]

    try:
        import jsonschema  # type: ignore
    except ImportError:
        jsonschema = None  # type: ignore
        if require_jsonschema:
            errors.append("--require-jsonschema set, but 'jsonschema' Python package is not installed")

    for skill_name, schema_file, example_file, mod_name, fn_name in contracts:
        schema_path = root / "skills" / skill_name / "assets" / schema_file
        example_path = root / "skills" / skill_name / "assets" / example_file
        if not schema_path.is_file() or not example_path.is_file():
            errors.append(f"Missing {schema_file} or {example_file} in skills/{skill_name}/assets/")
            continue

        schema_obj = json.loads(schema_path.read_text(encoding="utf-8"))
        example_obj = json.loads(example_path.read_text(encoding="utf-8"))

        scripts_dir = root / "skills" / skill_name / "scripts"
        sys.path.insert(0, str(scripts_dir))
        mod = __import__(mod_name)
        report = getattr(mod, fn_name)(example_path)
        for err in report.get("errors", []):
            errors.append(f"{skill_name} example validator error: {err}")

        if jsonschema is not None:
            try:
                jsonschema.validate(instance=example_obj, schema=schema_obj)
            except Exception as exc:
                errors.append(f"{skill_name} JSON Schema validation failed: {exc}")


def check_prototype_contracts(root: Path, require_jsonschema: bool, errors: List[str]) -> None:
    skill_dir = root / "skills" / "lz-ui-factory"
    assets_dir = skill_dir / "assets"
    scripts_dir = skill_dir / "scripts"
    schema_path = assets_dir / "board.schema.json"
    board_path = assets_dir / "board.json"
    scope_path = assets_dir / "scope.json"
    board_script = scripts_dir / "board.py"

    for path in (schema_path, board_path, scope_path, board_script):
        if not path.is_file():
            errors.append(f"lz-ui-factory: missing required file {path.relative_to(root)}")
            return

    try:
        import json
        import importlib.util
    except ImportError as exc:
        errors.append(f"lz-ui-factory: standard library import failed: {exc}")
        return

    try:
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        board_data = json.loads(board_path.read_text(encoding="utf-8"))
        scope_data = json.loads(scope_path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"lz-ui-factory: invalid JSON asset: {exc}")
        return

    try:
        import jsonschema  # type: ignore
    except ImportError:
        if require_jsonschema:
            errors.append("jsonschema is required (--require-jsonschema) but not installed")
    else:
        try:
            jsonschema.validate(instance=board_data, schema=schema)
            scope_schema = {
                "$schema": schema.get("$schema"),
                "$defs": schema.get("$defs", {}),
                "$ref": "#/$defs/scope",
            }
            jsonschema.validate(instance=scope_data, schema=scope_schema)
        except Exception as exc:
            errors.append(f"lz-ui-factory: schema validation failed: {exc}")

    prev_bytecode = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location("lz_ui_factory_board", board_script)
        if spec is None or spec.loader is None:
            errors.append(f"lz-ui-factory: unable to load {board_script.relative_to(root)}")
            return
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.load(board_path)
    except Exception as exc:
        errors.append(f"lz-ui-factory: board.load failed: {exc}")
    finally:
        sys.dont_write_bytecode = prev_bytecode


def scan_text_hygiene(path: Path, root: Optional[Path] = None) -> List[str]:
    """Scan a single text file for forbidden tokens, paths, and non-ASCII dashes."""
    errors: List[str] = []
    raw = path.read_text(encoding="utf-8")
    display_path = path.relative_to(root) if root is not None else path
    for label, regex in FORBIDDEN_PATTERNS:
        if regex.search(raw):
            errors.append(f"{display_path}: forbidden {label} detected")
    if path.suffix in {".json", ".html"} and JSON_HTML_DASH_ESCAPE_RE.search(raw):
        errors.append(f"{display_path}: escaped em/en-dash entity detected")
    return errors


def check_hygiene(root: Path, errors: List[str]) -> None:
    self_path = Path(__file__).resolve()
    for path in sorted(root.rglob("*")):
        if ".git" in path.parts or "__pycache__" in path.parts or not path.is_file():
            continue
        if path.resolve() == self_path:
            continue
        if path.suffix not in TEXT_SUFFIXES:
            continue
        errors.extend(scan_text_hygiene(path, root))


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate lz-skills repository standards and hygiene")
    parser.add_argument("--root", default=".", help="Repository root path")
    parser.add_argument(
        "--require-jsonschema",
        action="store_true",
        help="Fail if the optional jsonschema library is unavailable",
    )
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    errors: List[str] = []

    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        errors.append(f"Missing skills/ directory at {root}")
    else:
        for skill_dir in sorted(skills_dir.iterdir()):
            if skill_dir.is_dir():
                check_skill_package(skill_dir, errors)

    for md_file in sorted(root.rglob("*.md")):
        if ".git" not in md_file.parts:
            check_markdown_links(root, md_file, errors)

    check_json_contracts(root, args.require_jsonschema, errors)
    check_prototype_contracts(root, args.require_jsonschema, errors)
    check_hygiene(root, errors)

    if errors:
        print("REPOSITORY VALIDATION FAILED:", file=sys.stderr)
        for item in errors:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print("ALL REPOSITORY CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
