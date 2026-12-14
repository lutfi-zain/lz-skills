# lz-ui-factory

[MIT](https://opensource.org/license/mit) | [Agent Skills](https://agentskills.io/specification) | Python 3.9+ standard library for the offline viewer

UI engineering and product prototype factory. Use it either on-demand for production frontend/motion engineering (UI and motion diff reviews, codebase motion Scout/Subtract/Audit passes, primitive selection, optical typography, OKLCH and translucent surfaces, fluid gestures, dropped-frame/CLS fixes, and variant tuning) or end-to-end for greenfield and brownfield product discovery through a playable offline board or connected design canvas integrated with `lz-software-factory-lite`.

```mermaid
flowchart LR
  UI["UI Diff, Motion Audit, or Component Task"] --> ENG["Granular Engineering & Evaluation"]
  NEW["New Product Brief"] --> DISC["Discovery Interview & Route Inventory"]
  OLD["Existing Routes & Roles"] --> DISC
  DISC --> COMP["Compare Workflows & Mix"]
  COMP --> BOARD["scope.json & board.json"]
  BOARD --> CANVAS["Playable Board or Design Canvas"]
  CANVAS --> SYNC["Promote to DESIGN.md & OpenSpec"]
  SYNC --> VERIFY["Audit DOM & Pre-Release Sweep"]
```

## Two Operating Modes

### 1. Granular On-Demand Frontend & Motion Engineering

Stop cleanly at the requested deliverable without forcing a full canvas board:

- **UI & motion diff review:** Ranked findings (`Blockers / Should fix / Nits`) or structured motion reviews (`Before | After | Why` table + tiered `Block` / `Approve` verdict) against [evaluation.md](./references/evaluation.md).
- **Codebase motion operations:** Read-only *Scout* (5 to 7 opportunities + rejected candidates), *Subtract* pruning edits (with 6 removal-hazard checks + kept table), or 8-category *Audit* emitting self-contained execution plans under `plans/NNN-short-slug.md` and `plans/README.md`.
- **Production UI, component & motion engineering:** Inspect `package.json` to reuse installed primitives before adding libraries, apply optical typography, OKLCH/translucent surfaces, hover/touch intent guards, custom easing/choreography/springs/Reanimated 4 worklets, or 7-step dropped-frame (`60fps`/`120Hz`) and CLS fixes ([controls.md](./references/controls.md), [visual-system.md](./references/visual-system.md), [motion.md](./references/motion.md)).
- **Variant comparison & parameter tuning aid:** Isolated side-by-side variants (`0 ms` switcher) or focused live sliders for undecided numeric parameters with named curves, `1x`/`0.5x`/`0.25x` speed dividers, and versioned JSON configs ([exploration.md](./references/exploration.md)).
- **Discovery interview, usability script, or vocabulary contract:** One-question-per-turn participant/owner interview + `brief.md` ([discovery.md](./references/discovery.md)), or `**Term** - Definition` + close alternates + `Given / When / On / Verify` contract ([communication.md](./references/communication.md)).

### 2. Full-App Prototype & `lz-software-factory-lite` Integration

Produce linked artifacts from discovery through build verification:

1. **Brief (`WORK/brief.md`):** Captures problem, roles, Non-Goals, and excluded surfaces with authority and reason, feeding `docs/PRD.md`.
2. **Inventory (`scope.json`):** Freezes `{id, role, route, states}` independently from finished frames and feeds `docs/IA.md` routes with 1:1 parity against rendered pages.
3. **Prototype, Design System & Canvas (`board.json` -> `preview.html` + `handoff.json`):** Renders desktop and `390px` mobile screens onto an offline viewer or connected FigCraft, Figma, or Doop canvas; promotes verified tokens and component contracts into Pillar 02 `DESIGN.md` and Pillar 05 state/motion rules; and hands `scope.json` + `WORK/brief.md` + `handoff.json` into `lz-software-factory-lite` Step 4.5 `/openspec-propose`.
4. **Verdict:** Combines `Audit DOM`, responsive desktop (`1440px`) + mobile (`390px`) inspection, and the Step 5 pre-release sweep.

## Try it

- `/lz-ui-factory Review this PR UI diff for accessibility, layout stability, and motion regressions.`
- `/lz-ui-factory Audit motion across src/components and produce self-contained execution plans.`
- `/lz-ui-factory Build a reusable confirmation popover using our installed Radix primitives with origin-aware motion and 390px touch targets.`
- `/lz-ui-factory Bantu saya mencari masalah utama penjadwalan piket. Interview saya dulu, lalu buat prototype semua halaman.`
- `/lz-ui-factory Audit the current returns flow for staff and managers. Preserve deep links, compare two approval paths and build a local board.`
- `/lz-ui-factory Map every screen in this brief to the supplied Doop canvas, including failed requests and retries.`

Read [SKILL.md](./SKILL.md) for the workflow and [research.md](./references/research.md) for public sources. FigCraft, Figma, and Doop use the capabilities of the connected client. No accounts or MCP tools are required for local review.

## Run the example

From this skill's directory:

```sh
python3 scripts/board.py assets/board.json --out /tmp/shift-review.html --handoff /tmp/shift-handoff.json
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

Open `file:///tmp/shift-review.html`. Play the roster, request a swap, enter a fictional reason, and check the receipt. Withdraw the request. Use **Flow map** to try the failed connection and recovery. The example contains a component gallery and seven product scenes across three pages. The two viewports produce 16 frames. No request leaves the browser.

Choose a review frame, try the three presets, and use **Mix & tune** to combine the stacked layout with the approval callout. Adjust row padding, save the mix, and run **Audit DOM**. The report checks the current mix, not other presets or a screen reader session.

For a new project, freeze [scope.json](./assets/scope.json) independently of [board.json](./assets/board.json). The [schema](./assets/board.schema.json) describes the input; the compiler checks declared scope, state exceptions, actual fragment links, and spatial bounds. The [handoff checklist](./references/handoff.md) covers the implementation package.

Follow [canvas.md](./references/canvas.md) for your own inventory and fragments. The generated file contains the source content. Review it for private data before sharing. A local board does not update a remote design file.
