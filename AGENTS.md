# AGENTS.md

**Repository:** `lz-skills`
**Purpose:** Open-source Agent Skills registry distributed via `npx skills add lutfi-zain/lz-skills`

## Repository Layout

```text
skills/
└── <skill-name>/
    ├── SKILL.md       # YAML frontmatter + concise router/workflow (<500 lines)
    ├── README.md      # Human-facing overview, badges, diagram, and research links
    ├── references/    # On-demand progressive-disclosure specs (1 directory deep)
    ├── assets/        # Reusable templates, JSON schemas, example configs
    └── scripts/       # Zero-dependency CLI helpers and unit tests
```

## Agent Skills Spec Rules

- `name` in `SKILL.md` frontmatter must use lowercase `a-z`, `0-9`, and `-` only (`1..64` chars), matching the parent directory name.
- `description` must be `<= 1024` characters, define what the skill does and when to trigger (`5+` trigger intents), and be block-quoted with `>` when containing colons or hashes.
- `SKILL.md` must stay under `500` lines; push detailed checklists and rubrics into `./references/` and reusable files into `./assets/`.
- Keep all relative links from `SKILL.md` one level deep (`./references/<file>.md`, `./assets/<file>`, `./scripts/<file>`).

## Confidentiality & Writing Rules

- Never reference paid external courses, restricted third-party materials, private company codebases, credentials, or local workstation paths.
- Use clear, direct technical prose (no decorative emoji in headings, no fabricated metrics, and zero em-dash `U+2014` or en-dash `U+2013` characters).

## Verification Commands

```bash
# Run Python validator unit tests
python3 -m unittest discover -s skills/lz-software-factory-lite/scripts -p "test_*.py" -v

# Validate example JSON and assemble standalone file:// Decision Board HTML
python3 skills/lz-software-factory-lite/scripts/validate_decision_json.py \
  skills/lz-software-factory-lite/assets/decision-data.example.json \
  --template skills/lz-software-factory-lite/assets/decision-board-fui.html \
  --out /tmp/lz-decision-check.html
```
