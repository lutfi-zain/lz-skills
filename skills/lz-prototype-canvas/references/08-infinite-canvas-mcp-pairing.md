# Infinite Canvas Spatial Layout & MCP Pairing Guide

Build the entire application topology on a structured infinite spatial canvas (`Pages -> Artboards -> Reusable Components -> Wired Flows -> Developer Handoff`), synchronized cleanly with whichever canvas MCP server is connected in the active session (`FigCraft`, `Figma`, `Doop`, or `Standalone HTML` fallback).

## 1. Universal Infinite Canvas Topology (Platform-Neutral)

Never scatter screens across arbitrary `x/y` coordinates or bury empty, loading, and error variations out of sight. Organize every full-app canvas cleanly before drawing screens:

1. **Page `01` - Design System & Component Matrix (`DS`):**
   - Light/Dark color tokens in `OKLCH` sRGB gamut with computed WCAG contrast ratios (`>= 4.5:1` / `>= 3:1`).
   - `5`-step modular typographic scale (`xs`..`xl`) plus numeric `tabular-nums` specimens.
   - Core reusable component masters/variants (`default`, `hover`, `focus-visible`, `disabled`, `error`) and empty/skeleton patterns built **before** placing any application screen.
2. **Page `02` - Desktop Application Flows (`D1..Dn`):**
   - Horizontal main-journey rows (`x += frameWidth + 120px`), vertical branch rows (`y += frameHeight + 140px`) for modals, drawers, multi-step editors, and state variants (`empty`, `loading`, `error`, `overflow-100plus`).
   - Separate unauthenticated public routes (for example shared portal views) into a dedicated row cleanly separated from signed-in operator screens.
3. **Page `03` - Mobile `390x844` Responsive Views (`M1..Mn`):**
   - Mirror every primary route at `390x844` with verified `>= 44px` hit targets, `>= 16px` input font sizes, single-column stacking, and safe-area sticky bottom actions.
4. **Page `04` - Export / Print Artifacts & Handoff Flow Map (`P1`, `H1`):**
   - Document/PDF export sheets (`A4` or print views where relevant) plus a top-level flow overview summarizing routes, prototype start points, and component code paths.

Always encode this layout first in `.factory/canvas/canvas-manifest.json` and run `<SKILL_DIR>/scripts/validate_canvas_manifest.py` to confirm zero spatial collisions (`overlap == 0`), minimum gaps (`>= 48px`), non-happy state coverage (`empty`, `loading`, `error`), and mobile constraints before pushing frames to a canvas server.

---

## 2. MCP Adapter Pairing Protocols

Discover which MCP server or CLI is active in the session first; adapt without assuming tools unavailable on that server.

### Adapter A: FigCraft (`figcraft` MCP / `figcraft-cli`)
Native offline design & prototyping engine built around clean-room vector frames, auto-layout, variants, variables, and local `.figcraft` files.

- **Build Sequence:**
  1. Inspect commands with `list_commands` / `figcraft-cli commands --json` before calling unfamiliar command IDs.
  2. Create variables and styles first (`create_node`, `run_command` / `batch` atomic steps with `"as"` and `"$ref"` references so failed batches roll back atomically).
  3. Turn repeated widgets (buttons, inputs, cards, rows) into real reusable components (`component.create`, `component.combineVariants` with `Property=Value`, `component.addProperty`) and place copies via `instance.create` instead of duplicating raw layers.
  4. Configure auto-layout containers (`layout`, `gap`, `padding`, `sizingH`, `sizingV`) so text wraps naturally rather than manually positioning absolute coordinates inside cards.
  5. Wire prototype interactions (`proto.*` triggers/transitions + flow start node) across desktop/mobile artboards.
  6. Run `design.audit`, resolve open comment threads (`comment.list`), inspect `inspect_document` (`--no-system-fonts` for missing font checks), verify PNG outputs with `screenshot` / `export` (`PNG`/`PDF`), and expose dev tokens/components via Developer Mode (`design_context`, `component_mappings`).
- **Hard Guardrails:** Never invent Figma plugins (FigCraft executes WASM API v6 plugins only, never JS Figma plugins). Remember FigCraft `board` documents (`file.newBoard`) refuse prototyping/Developer Mode, so multi-screen interactive flows must live inside standard Design frames (`D*`, `M*`, `DS`).

### Adapter B: Figma Official MCP Server (`https://mcp.figma.com/mcp` & Desktop Dev Mode)
Official Figma Model Context Protocol integration spanning live design inspection and remote canvas authoring.

- **Write vs Capture Pairing Pattern (Remote Server):**
  - When converting a running web prototype or HTML build onto a Figma canvas quickly, run **`generate_figma_design`** into the target `fileKey` to capture pixel-accurate spatial geometry, layout spacing, and asset fills across pages.
  - When authoring or refactoring frames backed by live design system components, variables, and auto-layout rules, use **`use_figma`** directly against token libraries and component keys (transferring captured image/layout fidelity into clean component instances and removing raw flattened capture frames once parity matches).
- **Read & Verification Loop:**
  - Read existing system variables and components first via `get_variable_defs`, `get_libraries`, and `get_code_connect_map` so generated screens map directly onto real codebase components.
  - Inspect trees via `get_design_context` and lightweight XML outlines via `get_metadata`, verify visuals via `get_screenshot`, sync FigJam flows via `get_figjam`, and resolve stakeholder feedback via `get_comments`.
- **Desktop vs Remote Guardrail:** The local Desktop Dev Mode MCP server targets read-only inspection (`get_design_context`, `get_screenshot`, `get_variable_defs`); canvas write tools (`use_figma`, `generate_figma_design`) require the remote MCP server connection (`https://mcp.figma.com/mcp`) and an explicit target `fileKey`.

### Adapter C: Doop (`doop` MCP)
Shared live HTML/CSS infinite canvas where every frame renders real sandboxed DOM/CSS and reusable `<doop-use>` components.

- **Required First Step:**
  1. Call `get_guide({ topic: "doop-instructions" })` and inspect `get_canvas` (or `get_project_canvas`) to read existing pages, frames, and component inventory. Pick one stable `agent_name` across all calls and report status cleanly via `set_status`.
  2. Define design tokens FIRST in strict dependency order via `create_tokens` / `set_tokens` (semantic colors before base palettes; neutrals before accents; Tailwind v4 custom property naming like `--color-*`, `--spacing-*`, `--radius-*`, `--text-*`, with `themes: { "dark": ... }`).
  3. Build primitive components BEFORE composed patterns via `create_components` (`Button`, `Input`, `Badge` before `Card`, `Header`, `TableRow`) using `data-doop-prop`, `data-doop-if`, `data-doop-slot`, and optional `code` paths (`path`, `name`, `snippet`). Inside screen HTML, ALWAYS instantiate `<doop-use component="...">` instead of copying raw markup.
  4. Partition surfaces with `create_canvas_page` (for example Desktop Flows vs Mobile `390px` vs States & Overlays) and create screens with `create_frame` (or stream incrementally with `append_frame_html`, passing `fit_to_content` cleanly to avoid overflowing screens).
  5. Mark the prototype entry via `set_prototype_start`, inspect EVERY created/updated frame via `get_frame_screenshot`, resolve feedback threads (`get_feedback`, `reply_to_comment`, `resolve_comment`), and record durable visual taste choices (`<= 500` chars per topic) with `save_decision`.

### Adapter D: Standalone Zero-Server HTML Canvas (`--out`) Fallback
When running offline, on CI, or without any connected canvas MCP server:
- Assemble `.factory/canvas/preview.html` directly via `python3 "<SKILL_DIR>/scripts/validate_canvas_manifest.py" .factory/canvas/canvas-manifest.json --out .factory/canvas/preview.html`.
- Open `.factory/canvas/preview.html` directly over `file://` to pan spatial screen layout, verify `desktop`/`mobile` bounds, inspect `empty`/`loading`/`error` state coverage, trace flow edges, and verify readiness before writing production frontend code or importing later into FigCraft, Figma, or Doop.

## Completion Criteria

- [ ] `.factory/canvas/canvas-manifest.json` passes `validate_canvas_manifest.py` with zero spatial overlaps, `>= 48px` page spacing, complete `empty`/`loading`/`error` states, and `390x844` mobile bounds.
- [ ] Connected canvas adapter (`FigCraft`, `Figma MCP`, `Doop MCP`, or standalone `preview.html`) uses live token definitions and reusable component instances before composing screens, with `1:1` screenshots visually reviewed across frames.
