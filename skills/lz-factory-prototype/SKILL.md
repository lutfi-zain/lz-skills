---
name: lz-factory-prototype
description: >
  Self-invoke for product discovery through a clickable full-app prototype, especially
  brownfield redesigns, greenfield app concepts, PM brainstorming, UX research interviews,
  or an infinite canvas of every screen. Use for /lz-factory-prototype, "bikin prototype",
  "brainstorm produk", "interview saya dulu", "petakan semua halaman", "prototype aplikasi
  existing", "from PRD to clickable flows", or "prototype with FigCraft, Figma or Doop".
  Use for prototype flow maps, design-system-first canvas validation, variant mixing,
  rendered accessibility checks or developer handoff from a prototype. Connect roles,
  screens and recovery states. Not for isolated CSS fixes, production deployment or a general
  architecture plan.
license: MIT
---

# Product discovery and prototype factory

## When to Use

- Start with an idea, a feature request or conflicting user reports. Work with the requester as a product manager and UX researcher before choosing a solution.
- Extend a working product without breaking its existing journeys, or shape a new app from its first use through ongoing work and recovery.
- Deliver an interactive prototype and one navigable board of the entire agreed application. For an explicit interview, critique or experiment only, stop at that requested outcome. Resume from the last decision, not the opening question.

## Inputs

- A problem, example, PRD, existing product or repository. One is enough to start. Use the conversation language for discussion and the product's locale for UI.
- Use any supplied research, analytics definitions, design files, target devices, roles and non-negotiable rules. Ask only about material unresolved choices. A link is context, not permission to overwrite or publish a file.
- `SKILL_DIR` means the installed folder containing this file. Resolve package resources there. Create project artifacts in the project's established prototype area, otherwise `.factory/prototype/<slug>/` (called `WORK` below). Never write project content into the installed skill.

## Output Structure

For a full request produce these linked deliverables, reusing existing artifacts instead of keeping competing copies:

1. **Brief:** decision, affected roles, current path, desired outcome, evidence and uncertainty, alternatives, exclusions and test. Use [the working brief](./assets/brief.md) in `WORK/brief.md` or the equivalent existing document.
2. **Inventory:** freeze [scope.json](./assets/scope.json) from the approved brief and existing routes before drawing. Give role-specific surfaces distinct page IDs. Link every job and route to its page, including overlays and non-URL steps. Record excluded routes with authority and reason. Never derive expected scope from finished frames.
3. **Prototype and canvas:** real rendered frames, a working primary journey, alternate paths and recovery. Provide the exact file/link and starting point. Keep a board index and a local-to-remote ID map where relevant. A sitemap or a sheet of labeled rectangles is not a prototype.
4. **Verdict:** what changed, observed coverage vs expected, checks actually run, unresolved risks, and the next product decision. Distinguish stakeholder feedback, task observations and technical checks.

## Process

1. **Identify the decision and scope.** Read [discovery](./references/discovery.md). For any web surface, run [the web capability check](./references/web.md) before HTML, CSS, browser JS or implementation choices. For design-only work inspect the requested [canvas adapter](./references/adapters.md) before promising capabilities.
   - **Brownfield:** inspect actual entry points, role gates, deep links, state transitions, tokens, components, tests and available screenshots. Build an as-is inventory before proposals. Mark each item keep, change, add or retire, with evidence and migration impact. Record behavior that must stay unchanged.
   - **Greenfield:** identify the first user, trigger, workaround, shortest valuable result, repeat visit and failure recovery. Derive navigation from tasks, not a generic dashboard. Record what would disprove the idea.
   - **Mixed:** keep the existing shell, access model and conventions as constraints; use discovery for the new workflow. Reconcile both sets in one inventory. Don't treat an empty checkout as proof no product exists.
2. **Interview, then challenge.** Ask one unanswered decision-changing question and wait. Use neutral prompts for participants; give options and a recommendation only to decision makers. Follow [discovery](./references/discovery.md) through synthesis and test design. If evidence already settles a point, skip it. If instructed to proceed without questions, mark assumptions and build a reversible draft. Never simulate consent or research results.
3. **Choose what to learn.** Compare the current workaround with at least two meaningfully different paths when the solution is open. Recommend one, name a cost and a reversal signal. For divergent UI, style calibration, a live picker, creative tooling or reusable team rules, use [exploration](./references/exploration.md). Test the riskiest step first. Then complete the entire agreed inventory, including unchanged context. Do not shrink a full-app request to the experiment.
4. **Design the shared system and screen states.** Use [visual system](./references/visual-system.md) for hierarchy, type, color, layout, tokens and a component specimen. Reuse existing primitives first. Use [controls](./references/controls.md) for components, forms, touch, keyboard and accessibility; [motion](./references/motion.md) for gestures, interruption and timing; [communication](./references/communication.md) for naming, copy, reference media or demo packaging. Read only the branches in use. Design with plausible, anonymized data at real bounds.
5. **Assemble the board.** Follow the [canvas contract](./references/canvas.md) and [adapter playbooks](./references/adapters.md). Put the design system and component gallery first. Declare product pages, every entry and labeled transition, device sizes and individually justified state exceptions. Group by journey. For native-only work use the same coverage and spacing rules on returned IDs and actual bounds, not synthetic HTML. For local work follow [board.schema.json](./assets/board.schema.json) and [the example](./assets/board.json), create original fragments and shared styles, then run:

   ```sh
   python3 "$SKILL_DIR/scripts/board.py" "$WORK/board.json" \
     --out "$WORK/preview.html" --handoff "$WORK/handoff.json"
   ```

   [The builder](./scripts/board.py) checks scope, transitions, reachability and geometry before embedding the screens in [the offline viewer](./assets/viewer.html). Use Flow map to walk from entry to outcome, cancel, retry, denial and re-entry. When decisions remain open, compare variants on the same task, use Mix & tune and save the selected configuration.
6. **Prove the result.** Follow [evaluation](./references/evaluation.md). Run Audit DOM for the selected design, inspect all rendered frames at actual dimensions, exercise forms, transitions and recovery, test responsive boundaries and rerun after fixes. The [DOM checks](./assets/audit.js) do not certify accessibility. Verify focus, reduced motion and actual use separately. Compare with the brief and brownfield baseline. Run the neutral task with real participants only when available and authorized. If research is pending, deliver the test script instead of claiming validation.
7. **Hand off.** Complete [the export checklist](./references/handoff.md). Give the start link, a short task to try, decisions, expected vs verified counts, unresolved findings and missing access. Point to a specific next test. For method provenance or finding additional specialist skills see [research](./references/research.md).

## Critical Rules

- Separate what the code does, what the owner wants, what participants did and what you infer. Do not turn an interview with the owner into claims about customers.
- Prototype in isolation with safe fixture data and reversible local state. No live payments, invitations, account changes, production imports, public sharing or external uploads without explicit authorization. Preserve existing user sessions and collaborators' edits.
- Never invent routes as existing, user quotes, performance numbers, permissions, links, screenshots or successful remote writes. Surface inaccessible screens and missing adapters explicitly.
- No forced wizard for settled decisions. No generic visual reset in a brownfield product. No approval by silence, and no production rollout as part of prototyping.
