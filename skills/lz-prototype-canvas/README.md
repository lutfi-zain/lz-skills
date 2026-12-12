<div align="center">

# lz-prototype-canvas

**User Prototype Interviews, Perceptual Design Craft, and Multi-MCP Infinite Canvas Workflows**

[![Agent Skill Spec](https://img.shields.io/badge/Agent_Skill-v1.0.0-09090B?style=for-the-badge)](https://agentskills.io/specification)
[![Validate CI](https://img.shields.io/github/actions/workflow/status/lutfi-zain/lz-skills/validate.yml?branch=main&style=for-the-badge&logo=githubactions&label=CI)](https://github.com/lutfi-zain/lz-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-F2F4F6?style=for-the-badge)](https://github.com/lutfi-zain/lz-skills/blob/main/LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B_Stdlib-3776AB?style=for-the-badge&logo=python&logoColor=white)](#cli-validation-and-preview)

[![FigCraft Ready](https://img.shields.io/badge/Canvas-FigCraft-EB5A36?style=flat-square)](#mcp-infinite-canvas-pairing)
[![Figma MCP](https://img.shields.io/badge/Canvas-Figma_MCP-1C1D21?style=flat-square)](#mcp-infinite-canvas-pairing)
[![Doop MCP](https://img.shields.io/badge/Canvas-Doop_MCP-141517?style=flat-square)](#mcp-infinite-canvas-pairing)
[![WCAG AA + APCA](https://img.shields.io/badge/Craft-WCAG_AA_%2B_APCA-09090B?style=flat-square)](#craft-reference-architecture)

</div>

---

## Why this skill exists

Generating UI code straight from a prompt jumps past real user constraints, mixes incompatible tokens, skips empty and error screens, breaks on mobile `390px` viewports, and produces flat templates disconnected from visual canvases. `lz-prototype-canvas` enforces a complete workflow: structured pre-build user discovery, isolated exploratory direction checks, calibrated `OKLCH` design tokens, hostile stress testing, and spatially verified infinite canvas assembly synchronized across **FigCraft**, **Figma Official MCP**, **Doop MCP**, or standalone `file://` HTML.

## How the workflow runs

```mermaid
flowchart LR
    SCAN["0. Detect Stack & MCP"] --> ASK["1. Prototype Interview"]
    ASK --> EXPLORE["2. Variant Harness (If Open)"]
    EXPLORE --> DS["3. OKLCH Design System"]
    DS --> CANVAS["4. Spatial Canvas + MCP Sync"]
    CANVAS --> AUDIT["5. Stress Test & Zero-CLS Audit"]

    style SCAN fill:#09090B,stroke:#F2F4F6,color:#F2F4F6
    style CANVAS fill:#141517,stroke:#EB5A36,color:#F2F4F6
    style AUDIT fill:#1C1D21,stroke:#F2F4F6,color:#F2F4F6
```

## Craft Reference Architecture

| Reference Module | Focus Area | Concrete Rules Enforced |
|---|---|---|
| `01-product-interview-and-prototyping.md` | Discovery & divergence | `1`-question interview turns, visitor modes, isolated `/proto/` variants, Mix Matrix, seeded generator labs |
| `02-design-system-and-visual-physics.md` | Tokens, type & anti-slop | `OKLCH` sRGB clamping + P3 layer, APCA `|Lc|` + WCAG AA, `5`-step scales, `tabular-nums`, concentric radii |
| `03-components-forms-and-states.md` | APIs & form validation | `80/20` composition, dual controlled parity, `>= 16px` coarse inputs, blur-then-`onChange`, `4s`/`6s` toast holds |
| `04-motion-interaction-and-gestures.md` | Motion & direct gestures | `0ms` frequent tools, `<= 300ms` transitions, trigger `transform-origin`, `visualDuration` springs, drag tension curves |
| `05-mobile-touch-and-accessibility.md` | Mobile & ARIA floor | `(hover: hover)` gating, `>= 44x44px` hit areas, `100dvh`/`100svh`, safe areas, `visualViewport` keyboard offset |
| `06-stress-testing-cls-and-polish.md` | Stability & hostile data | Zero-CLS catalog, `9`-family `Break-UI` cases, `13` instant-flag triggers, `9`-lane pre-production sweep |
| `07-ui-vocabulary-and-ux-copy.md` | Shared critique language | Visual/engineering glossary plus sentence-case, specific-verb UX copy stripped of template fluff |
| `08-infinite-canvas-mcp-pairing.md` | Spatial multi-MCP execution | Multi-page layout (`DS`, `D*`, `M*`, `P*`, `H1`) wired for FigCraft, Figma MCP, Doop MCP, and HTML fallback |

## MCP Infinite Canvas Pairing

After locking `docs/PROTOTYPE_BRIEF.md`, `DESIGN.md`, and `.factory/canvas/canvas-manifest.json`, the skill routes frames and component instances into your active canvas environment:

- **FigCraft (`figcraft` MCP / `figcraft-cli`):** Builds variables/styles, `component.combineVariants` sets, `instance.create` screen trees, auto-layout frames, interactive `proto.*` wiring, `design.audit`, and Developer Mode mappings.
- **Figma Official MCP (`https://mcp.figma.com/mcp` & Desktop):** Pairs `generate_figma_design` layout captures with component/variable-backed `use_figma` edits, reading design context and libraries via `get_variable_defs` and `get_code_connect_map`.
- **Doop (`doop` MCP):** Initializes `get_guide`, defines ordered CSS custom property tokens (`create_tokens`), registers `<doop-use>` primitives (`create_components`), partitions platform pages (`create_canvas_page`), creates HTML artboards (`create_frame` with `fit_to_content`), sets prototype start frames, and inspects screenshots.
- **Standalone Zero-Server Fallback (`--out`):** Generates an interactive `file://` spatial canvas viewer (`preview.html`) when working offline or prior to pushing frames remotely.

## CLI Validation and Preview

Run the zero-dependency Python 3 validator from inside any project repository to verify zero screen overlaps (`overlap == 0`), minimum spatial gutters (`>= 48px`), non-happy state coverage (`empty`, `loading`, `error`), mobile touch floors (`>= 44px` hit area, `>= 16px` inputs), valid flow links, and dash-free strings:

```bash
# Validate canvas manifest (exits 0 on pass, 1 on overlap/schema/a11y violation)
python3 "<SKILL_DIR>/scripts/validate_canvas_manifest.py" .factory/canvas/canvas-manifest.json

# Validate and emit standalone file:// spatial overview HTML
python3 "<SKILL_DIR>/scripts/validate_canvas_manifest.py" \
  .factory/canvas/canvas-manifest.json \
  --out .factory/canvas/preview.html
```

## Local Verification

```bash
python3 -m unittest discover -s skills/lz-prototype-canvas/scripts -p "test_*.py" -v
```

## License

[MIT License](https://github.com/lutfi-zain/lz-skills/blob/main/LICENSE)
