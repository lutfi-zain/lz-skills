# AGENTS.md

**Repository:** `lz-skills`
**Purpose:** Open-source Agent Skills registry distributed via `npx skills add lutfi-zain/lz-skills`

## Repository Layout

```text
skills/
└── <skill-name>/
    ├── SKILL.md       # YAML frontmatter + concise router/workflow (<500 lines)
    ├── README.md      # Human-facing overview, badges, diagram, and verification CLI
    ├── references/    # On-demand progressive-disclosure specs (1 directory deep)
    ├── assets/        # Reusable templates, JSON schemas, example configs
    └── scripts/       # Zero-dependency CLI helpers and unit tests
scripts/
└── validate_repo.py   # Cross-repo hygiene, frontmatter, link, and schema gate
```

## Agent Skills Spec Rules

- `name` in `SKILL.md` frontmatter must use lowercase `a-z`, `0-9`, and `-` only (`1..64` chars), matching the parent directory name.
- `description` must stay within `1024` characters, explain what the skill does and when to trigger (`5+` intent phrases), and be block-quoted with `>` when containing colons or hashes.
- `SKILL.md` must stay under `500` lines; move checklists and rubrics into `./references/` and reusable files into `./assets/`.
- Keep all relative links from `SKILL.md` one level deep (`./references/<file>.md`, `./assets/<file>`, `./scripts/<file>`). Never add `../` parent escapes inside `skills/<skill>/` docs because `npx skills add` installs packages standalone.

## Confidentiality & Writing Rules

- Never reference paid external courses, restricted third-party materials, internal rule codes, private company codebases, credentials, or local workstation paths.
- Use direct technical prose without decorative emoji in headings, fabricated numbers, empty adverbs, or em-dash (`U+2014`) / en-dash (`U+2013`) characters.

## Verification Commands

```bash
# Run Python unit test suites for all skills
# (includes test_skill_packaging.py: frontmatter version, per-pillar research matrix, dash hygiene)
python3 -m unittest discover -s skills/lz-software-factory-lite/scripts -p "test_*.py" -v
python3 -m unittest discover -s skills/lz-factory-prototype/scripts -p "test_*.py" -v

# Cold-start test from outside the repository
REPO_ROOT="$PWD"
(cd /tmp && python3 "$REPO_ROOT/skills/lz-software-factory-lite/scripts/validate_decision_json.py" \
  "$REPO_ROOT/skills/lz-software-factory-lite/assets/decision-data.example.json" \
  --out /tmp/lz-decision-check.html)
(cd /tmp && python3 "$REPO_ROOT/skills/lz-factory-prototype/scripts/board.py" \
  "$REPO_ROOT/skills/lz-factory-prototype/assets/board.json" \
  --out /tmp/lz-factory-check.html \
  --handoff /tmp/lz-factory-handoff.json)

# Run repository-wide frontmatter, link, JSON Schema, and hygiene gate
python3 scripts/validate_repo.py
```
