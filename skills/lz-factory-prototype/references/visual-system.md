# Visual decisions across screens

Use this procedure to establish a visual language, extend an existing product, diagnose inconsistent screens or judge the system as a whole. For a prototype, keep decisions in the prototype and its handoff. Changing shared code, enforcement or team policy requires separate authority. In a review, report evidence without editing the product.

## Find the starting point

**Existing product.** Identify the active styling mechanism, loaded theme, reusable component boundary, preview gallery and guidance. Trace a rendered element back to its definitions and callers. Distinguish authored values from generated outputs and unused files. Confirm uncertain ownership before treating a feature-specific pattern as shared. Include an unchanged representative frame on the canvas.

Inventory color, typography, spacing, corner, depth and motion values with usage counts and example locations. Map recurring raw values to the jobs they perform. Show near matches side by side in context. Merge only with approval and only if they should change together. Identical colors for a grid line and a disabled label may need different mappings in another mode. Preserve intentional distinctions. Record unsupported uses separately from known migration work.

**New product.** Use interview evidence for the audience, most frequent task, working environment, content density, supported scripts, display modes and brand constraints. Resolve missing high-impact choices with examples. Start with the roles needed by the first complete workflow. Compare a busy screen with a sparse one before expanding the system. Mark defaults as provisional until accepted.

Maintain one authoritative definition per decision in the project's existing format. Map base values to semantic roles, then have components consume those roles. For example, a dispatch timeline uses `stop.conflict.text` on `stop.conflict.fill`; both refer to palette entries that can vary by theme. Specify the purpose, allowed backgrounds, example use and any justified alternative. Derive platform artifacts from the same definitions. Verify that the actual preview loads them.

## Arrange information before styling

Write down what users must notice, compare and do. Order the screen and reading sequence accordingly. In dispatch, a late stop needs its promised window, assigned driver and reason for delay together. Align times down the list. Put "Reassign stop" at the point of decision. Keep route deletion separate. Give the current task one dominant action when a next step exists. A monitoring view may need none.

- Use destination links for distinct places, tabs for alternative views of one subject and buttons for actions. Group settings by user goal. Use interview terms in navigation and persistent field labels.
- Use shared alignment edges. Give related items less space than unrelated groups. Set spacing on the container so omitted children leave no holes. Widen or collapse columns where real labels, actions or data stop fitting. Keep the focused item visible beneath fixed controls.
- Distinguish first use, no matches, denied access and failed retrieval. For example, offer "Clear filters" when filters hide every stop. For a failed reassignment, identify the conflict, retain the edit and offer a way to choose a different driver.

If the result looks interchangeable with another product, hide the branding. Remove duplicate summaries, unsupported claims, redundant decoration and generic panels that compete with the work. Replace equal-weight tiles with a structure that expresses the domain, such as a time axis shared by route rows. Repeat a meaningful cue, such as the same deadline marker in list and detail. Check that a reviewer can locate the urgent stop and explain the next step without relying on color or a walkthrough.

## Set and test type

Define each text role by family, size, weight, leading, tracking and wrapping. Check glyph coverage and distinguishable characters in actual identifiers. Load only required styles and scripts. On the web use compressed font files such as WOFF2, specify supported variable ranges and match fallback metrics. Inspect the rendered face and weights, including delayed or failed loading. Check for synthetic bold, missing glyphs and shifted controls.

Start reading text near 1rem with line height around 1.5 and a measure near 65 characters for Latin prose. Tighten heading leading only if accents and descenders remain clear. Balance short headings, allow paragraphs to flow and inspect uppercase labels for crowding. Align comparable numbers by place value and enable tabular figures for updating times. Reserve space for changes in digit count.

Let names wrap before hiding useful information. Supply an accessible way to expand clipped text. Keep units with quantities and allow long identifiers to break without changing copied data. Mark language and direction, use logical alignment and check translated labels, mixed-direction content and enlarged text. Keep links recognizable, text selection legible and touch input text at least 16 CSS pixels on the web to avoid focus zoom.

## Calibrate color and depth

1. **Choose roles in context.** Separate actions, selected items, system status and warnings by wording or shape as well as color. For new ramps, adjust perceptual lightness in OKLCH around a chosen hue. Reduce chroma as needed to fit the target gamut. Compare different hues relative to each hue's available chroma. Keep an sRGB equivalent for wider-gamut accents. When converting existing values, compare rendered results and retain formats required by consumers.
2. **Adapt each mode.** Reassign roles for background, recessed areas, overlays, text, edges and accents. Tune colored text, tints and filled actions separately. In dark mode, distinguish elevated areas with a surface step or a light edge where shadows disappear. Verify the same visual ordering survives a theme switch.
3. **Measure actual pairs.** Include transparency, underlying images, interaction states and the least favorable part of gradients. For WCAG 2 AA use at least 4.5:1 for ordinary text, 3:1 for large text (18 pt regular or 14 pt bold) and 3:1 for essential non-text controls and indicators against adjacent colors. Adjust lightness and remeasure; a difference in OKLCH lightness alone proves nothing. Record any supplementary perceptual contrast assessment separately, with text size and weight.
4. **Show boundaries deliberately.** Use dividers for adjacent rows and a restrained contact shadow with softer spread for floating content where appropriate. For closely nested concentric corners, start with `max(0, outer radius - total inset)`. Inspect edges at actual pixel density. Use an inset neutral outline where media blends into its container. If a decorative gradient bands, adjust intermediate stops. Keep fades off readable scroll content.

## Make reusable decisions enforceable

For each shared component, record its purpose, a working use, supported states and sizes, permitted caller changes and any measurable limits. For recurring misuse, describe the consequence and replacement. Example: the route link needs navigation semantics so dispatchers can open another route separately; use the action control for reassignment. Prefer a supported variant or surrounding layout to an internal style override.

For authorized setup, use the stack's types, lint rules or validation facilities. Read contracts and tokens directly. Detect unknown roles, hardcoded substitutes, unsupported overrides, duplicated controls and stale generated output. Diagnostics should locate the violation and suggest a valid correction. Use an edit-time check where available and the same policy in continuous integration. Track approved legacy findings by stable location, rule, offending expression and count. Reject new occurrences, retire resolved ones and never exempt failed checks or generation mismatches. Start new work without exemptions.

For an audit, measure definition coverage, component guidance, override restrictions and actual enforcement separately. Report counts with denominators and source locations. If permitted, probe a prohibited override and a valid control in a disposable copy. Check which diagnostic fired. Give a fresh implementer a fixed task such as adding a driver-availability filter without coaching. Compare detected violations, corrected ones and misses. Mark absent evidence as untested. Prioritize missing definitions before rules that depend on them.

## Inspect the system together

Extend the existing internal gallery or add a dedicated canvas area. Render the real components and resolved styles without gallery-only corrections. If only tokens exist, compose a sample screen using those roles and flag missing components. If there is no formal system, show duplicates as found.

Display foreground/background pairs with measured contrast, multiline type and figures, nested surfaces, icons at use size and motion samples with explicit playback. Include each component with relevant variants, longest plausible labels, pending, unavailable, invalid and empty states. Let reviewers operate overlays. End with a complete task screen assembled from those parts. Compare gallery coverage with the shared inventory.

Inspect each mode at full scale on narrow and wide views. Check optical icon alignment, consistent strokes, keyboard focus, hover where supported and press feedback without reflow. Aim for nonoverlapping touch targets of at least 44 by 44 CSS pixels or the platform equivalent. Reserve image and loading space. Verify saved theme and density on first paint. Check safe areas, native scrolling, overlay order and decorative layers that could intercept input. Honor reduced motion.

Report failures by impact with frame, state, measured evidence and owning definition. Separate taste decisions from defects. After an approved correction, revisit the same comparison and affected screens. Report which combinations you actually inspected.
