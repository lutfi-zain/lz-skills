---
name: lz-prototype-canvas
description: >
  Conduct structured user prototype interviews, build multi-variant UI explorations,
  apply high-craft design system physics, and assemble complete multi-page infinite
  canvases (Design System, desktop routes, mobile 390px views, error/empty states,
  and flow maps) paired with FigCraft, Figma Official MCP, Doop MCP, or standalone
  file:// HTML. Use when designing an app UI from scratch, running a prototype
  interview, creating all application screens on an infinite canvas, stress-testing
  UI states, auditing layout shifts, or when the user says "/lz-prototype-canvas",
  "prototype interview", "infinite canvas", "design all app screens", "pair with
  figcraft", "pair with figma", "pair with doop", or "UI stress test".
license: MIT
metadata:
  author: lutfi-zain
  version: "1.0.0"
compatibility: "Designed for Antigravity, Claude Code, Codex, Pi, OpenCode, and Agent Skills v1 compatible agents. Uses Python 3.9+ stdlib for spatial canvas validation and standalone file:// preview generation, pairing natively with FigCraft, Figma MCP, and Doop MCP."
---

# LZ Prototype & Infinite Canvas

A structured product-prototyping and infinite-canvas workflow spanning user discovery interviews, exploratory UI variance testing, perceptual OKLCH design systems, stress-tested responsive screen states, and multi-adapter infinite canvas assembly (`FigCraft`, `Figma`, `Doop`, or standalone `file://` HTML).

## When to Use

- Turning an application idea or PRD into an interactive prototype workflow after clarifying real user pain, visitor mode (`Operate`, `Read`, `Persuade`, `Experience`), worst-case content ranges, and edge states.
- Generating an entire application's UI architecture onto one cohesive infinite canvas (`Design System` + `Desktop Routes` + `Mobile 390px` + `Empty/Loading/Error States` + `Flow Map`).
- Exploring undecided layout or interaction directions cleanly inside isolated `/proto/*` harnesses (`3-5` named axis variants + Mix Matrix) before locking tokens and screens.
- Pairing unified component systems and multi-screen prototypes across **FigCraft MCP/CLI**, **Figma Official MCP**, **Doop MCP**, or zero-server standalone HTML.

## Inputs

- **Product Context or PRD:** Existing PRD/brief, feature list, target routes, or active project repository.
- **Target Language:** Match the user's conversation language (`en`, `id`, etc.) across interview rounds, brief docs, canvas manifests, and shipped UI microcopy.
- **Canvas Target (Optional):** Active MCP server or CLI target (`figcraft`, `figma`, `doop`, or `standalone-html` fallback).

## Output Structure

Write planning and validation artifacts progressively inside `.factory/canvas/` and repo docs before pushing frames or writing production components (templates live in `./assets/`):

```text
docs/
└── PROTOTYPE_BRIEF.md               # Confirmed interview verdict, visitor mode, ranges, screen matrix
DESIGN.md                            # Compact OKLCH tokens, 5-step type scale, component contracts
.factory/canvas/
├── canvas-manifest.json             # Validated spatial board bounds, routes, states, a11y, flows
└── preview.html                     # Zero-server file:// spatial overview generated on --out
```

Target canvas output follows the connected adapter (`design/*.figcraft`, Figma remote `fileKey`, Doop canvas ID, or `.factory/canvas/preview.html`).

## Process

Let `<SKILL_DIR>` denote the directory holding this `SKILL.md` whenever running scripts or opening templates from inside any project repository.

### Step 0: Detect Stack, Design Authority & Canvas Adapter

Inspect repository styling setup (`package.json`, `DESIGN.md`, Tailwind `@theme`, CSS Modules/tokens) and check active canvas integrations (`FigCraft`, `Figma MCP`, `Doop MCP`, or offline fallback) before asking questions:
- Conform strictly to the codebase's existing styling architecture rather than layering a parallel system.
- Identify which visual layers already exist (`DESIGN.md`, reusable UI primitives, `.figcraft`/Figma/Doop links) and keep settled decisions locked.

### Step 1: Socratic User Prototype Interview

Read `./references/01-product-interview-and-prototyping.md` and run a tight `1`-question-per-turn discovery pass (`2` to `15` turns max), proposing a concise recommended answer with each question:
1. Lock the **named target user**, current painful workaround, and single observable **primary workflow outcome**.
2. Classify each surface's dominant **Visitor Mode** (`Operate`, `Read`, `Persuade`, `Experience`) plus Light/Dark rationale anchored in the real usage scene.
3. Capture **worst-case data bounds** (`0` empty, `1` item, `100+` rows, unbroken strings, `404` media) and **required states** (`default`, `empty`, `loading > 400ms`, `error`, `disabled`).
4. Present `./assets/prototype-brief-template.md` instantiated as `docs/PROTOTYPE_BRIEF.md` (including explicit complete route/screen inventory) for user sign-off.

### Step 2: Exploratory Direction Selection (Conditional)

Whenever layout hierarchy, workflow split, or motion grammar remains open after Step 1:
- Build `3` (max `5`) isolated throwaway variants inside `/proto/<slug>` diverging on named behavioral axes (never accent-color-only tweaks), rendering `1:1` full-viewport views with hostile real content and neutral harness picker chrome.
- Offer parameter sliders (writing CSS custom properties directly, with `0.25x / 0.5x / 1x` playback speeds) or a compact Cross-Variant Mix Matrix (`<= 8` rows) when synthesizing feedback across variants, record the winning direction + rejection reasons, and delete throwaway prototype branches on promotion.

### Step 3: Design System Foundation Before Any Screen

Read `./references/02-design-system-and-visual-physics.md` and build the visual foundation first:
1. Lock `OKLCH` sRGB gamut-clamped tokens across Light and Dark surfaces with computed contrast (`>= 4.5:1` / `>= 3:1` WCAG + APCA floors; never invert Light tokens mechanically).
2. Lock the `5`-step modular `rem` type scale, `font-synthesis: none`, `tabular-nums`, constant hover weights, concentric corner radii (or uniform sharp bevels), and single-cue elevation rules.
3. Strip template artifacts (gradient headlines, floating glows, `3`-card emoji grids, fabricated metrics) and verify UX copy rules in `./references/07-ui-vocabulary-and-ux-copy.md`.
4. Instantiate the **Design System (`DS`)** board as Page `01` on the infinite canvas with reusable token styles and interactive component primitives before composing any page screen.

### Step 4: Infinite Canvas Composition & Spatial Validation

Load targeted domain references on demand while composing **every** application page (`desktop` + `mobile 390px` + overlays + `empty`/`loading`/`error` state coverage):
- Read `./references/03-components-forms-and-states.md` for component slots, blur-then-`onChange` validation, fixed-width buttons, and `4s/6s` hold-pausing toasts.
- Read `./references/04-motion-interaction-and-gestures.md` for `0ms` keyboard/frequent tools, `<= 300ms` transitions, trigger-side `transform-origin`, interruptible animations, tooltips (`500ms`/`300ms` warm), safe-triangle submenus, and drag curves.
- Read `./references/05-mobile-touch-and-accessibility.md` for capability queries (`(hover: hover) and (pointer: fine)`), `>= 44x44px` non-overlapping tap targets, `>= 16px` coarse-pointer inputs, `100dvh`/`100svh`, safe-area insets, and keyboard focus traps.
- Author `.factory/canvas/canvas-manifest.json` following `./assets/canvas-manifest.schema.json` and run the spatial validator before pushing frames:

```bash
python3 "<SKILL_DIR>/scripts/validate_canvas_manifest.py" \
  .factory/canvas/canvas-manifest.json \
  --out .factory/canvas/preview.html
```

- Read `./references/08-infinite-canvas-mcp-pairing.md` and push the verified token system, reusable components, desktop routes (`D1..Dn`), mobile `390x844` screens (`M1..Mn`), printable/handoff frames (`P1`, `H1`), and interactive flow edges to **FigCraft**, **Figma MCP**, or **Doop MCP** (or open `.factory/canvas/preview.html` over `file://`).

### Step 5: Hostile Stress Test, Zero-CLS Audit & Multi-Device Polish

Read `./references/06-stress-testing-cls-and-polish.md` before signing off on any prototype or infinite canvas:
1. Run `Break-UI` worst-case data checks (`0`/`1`/`1000+` items, long strings, XSS literals, `404` media, `200%` text zoom, `dir="rtl"`) and verify zero CLS across cold/slow-network loads.
2. Inspect `1:1` screenshots of EVERY canvas frame (Desktop + Mobile `390px` + Light/Dark + Empty/Error states) cleanly via native canvas screenshot tools (`FigCraft screenshot`, `Figma get_screenshot`, `Doop get_frame_screenshot`, or browser checks) and clear `13` sight-flag escalation triggers before developer handoff.

## Critical Rules

- **Design system before application screens:** Build and verify tokens, type scale, and core component masters (`Page 01`) before assembling application pages on any infinite canvas.
- **Cover non-happy paths visually:** Include `empty`, `loading (> 400ms skeleton)`, `error`, and mobile (`390x844`) views on the infinite canvas rather than rendering desktop happy paths alone.
- **Pair cleanly via verified MCP surfaces:** Check real server tools/guides (`doop get_guide`, `figcraft list_commands`, `figma get_variable_defs` / `use_figma` / `generate_figma_design`) before pushing frames, and reuse component instances rather than duplicating raw layers.
- **Load only relevant craft modules:** Keep context lean by loading `./references/01-*.md` to `./references/08-*.md` only at the active workflow stage.
- **Plain verifiable craft:** Reject placeholder `Lorem ipsum`, `John Doe`, invented stats, decorative template slop, em-dashes (`U+2014`), or en-dashes (`U+2013`).

## References & Assets Index

- `./references/01-product-interview-and-prototyping.md` - Socratic interview rules, surface modes, multi-variant harnesses, Mix Matrix, pattern labs
- `./references/02-design-system-and-visual-physics.md` - Sequential `DESIGN.md`, OKLCH/P3 contrast math, typography, surfaces, iconography, anti-slop gates
- `./references/03-components-forms-and-states.md` - Composable component APIs, dual state parity, forms/validation, error/empty/toast state rules
- `./references/04-motion-interaction-and-gestures.md` - Frequency gates, curves/springs, interruptibility, hover intent, menus, dragging mechanics
- `./references/05-mobile-touch-and-accessibility.md` - Capability queries, `>= 44px` hit areas, `>= 16px` coarse inputs, safe areas, keyboards, ARIA
- `./references/06-stress-testing-cls-and-polish.md` - Zero-CLS audit catalog, `Break-UI` worst-case catalog, `13` escalation triggers, `9`-lane sweep
- `./references/07-ui-vocabulary-and-ux-copy.md` - Visual/engineering critique glossary and anti-slop UX copywriting rules
- `./references/08-infinite-canvas-mcp-pairing.md` - Multi-page infinite canvas layout and pairing workflows (`FigCraft`, `Figma`, `Doop`, `Standalone HTML`)
- `./assets/prototype-brief-template.md` - Structured interview brief, state matrix, and complete screen plan template
- `./assets/canvas-manifest.schema.json` - Formal JSON Schema (`1.0.0`) for spatial infinite canvas bounds, states, a11y, and flows
- `./assets/canvas-manifest.example.json` - Validated example multi-page infinite canvas manifest
- `./scripts/validate_canvas_manifest.py` - Zero-dependency spatial overlap, state coverage, mobile floor validator & `file://` preview emitter
