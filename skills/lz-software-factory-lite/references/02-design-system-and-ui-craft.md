# Pillar 02: Design System, Tokens & UI Craft

Establish `DESIGN.md` and visual structure before implementing frontend components. Design for the actual work users perform on each screen (`Operate` operational dashboards, `Read` documents/portals, `Persuade` landing pages, or `Experience` showcases) using measurable visual physics rather than arbitrary styling defaults.

## 1. Perceptual Color Architecture (`OKLCH`)

Author color tokens in `oklch(L C H)` so perceived brightness (`L`, `0..1`), vividness (`C`), and hue (`H`, `0..360`) track human vision instead of distorted HSL brightness:
- **Luminance Cutoff & Contrast Pairs:** Surfaces above `L = 0.6` require dark text; surfaces at or below `L = 0.6` require light text. Repair failing pairs by widening the `L` gap while keeping `H` constant and clamping `C` cleanly inside the sRGB display gamut (add `@media (color-gamut: p3)` only as a progressive layer).
- **Accessible Thresholds:** Maintain at least `4.5:1` WCAG 2 AA contrast (`|Lc| >= 75` APCA) for body/UI text (`14-16px`) and `3:1` for large text and non-text borders/icons across both Light and Dark themes.
- **Scale & Hue Discipline:** Keep a single tonal ramp on one fixed hue (`<= 10` degree drift across steps). Cap the active UI palette to `2-3` neutral/surface colors plus `1` deliberate brand accent and clean semantic state colors (`Paid` green kept visibly separated from `Brand` hue).
- **Designed Dark Surfaces:** Do not invert Light colors mechanically. Build Dark mode on stepped surface luminance where closer elements read subtly lighter (`#09090B` canvas -> `#141517` surface -> `#1C1D21` elevated layer), and pick Dark accent text/fills per role so badges remain legible without turning pastel or muddy.

## 2. Typography & Numerical Integrity

- **5-Step Scale Cap:** Define `5` modular token sizes (`xs`, `sm`, `base`, `lg`, `xl`) inside `DESIGN.md`. Avoid ad-hoc one-off pixel sizes across screens.
- **Tabular Numerals:** Apply `font-variant-numeric: tabular-nums` to prices, counters, table numbers, timestamps, and KPI totals so changing values never jiggle horizontally.
- **Constant Weight on Interaction:** Never change `font-weight` on `:hover` or active selection (bold text widens bounding boxes and shifts neighboring elements). Signal active state via color, background fill, or a border indicator.
- **Measure & Wrapping:** Keep prose line length around `60-75` characters, body line-height `1.5-1.6`, heading line-height `~1.1` with `text-wrap: balance` on `h1`-`h3`, negative tracking on large headings, slight positive tracking on uppercase labels, and `font-synthesis: none`.

## 3. Surfaces, Concentric Geometry & Hierarchy

- **Unified Corner Rules:** Keep nested radii strictly concentric (`innerRadius = outerRadius - padding`), or keep a deliberate zero-radius beveled/chamfered geometry uniformly without mixing rounded pills next to sharp cards.
- **Deliberate Elevation:** Pair subtle layered shadows on light themes with crisp `1px` low-alpha border rings (`rgba(255,255,255,0.08-0.16)`) on dark themes.
- **Scoped Stacking Context:** Assign `z-index` values from a short named scale (`dropdown: 100`, `modal: 200`, `tooltip: 300`, `toast: 400`) and use `isolation: isolate` on self-contained modules.
- **One Dominant CTA per Viewport:** Secondary controls must look visually quieter; never place destructive actions right next to high-frequency primary actions without friction or visual separation.

## 4. Component Contracts (`whenToUse` & `whenNotToUse`)

Document reusable UI primitives inside `DESIGN.md` with explicit boundaries:
- **Composition over Configuration:** Prefer composable child slots (`CardHeader`, `CardBody`, `CardFooter`) over monolithic 20-prop config objects.
- **Controlled & Uncontrolled Parity:** Support both `value`/`onChange` and `defaultValue` when a component owns interactive state.
- **State Completeness:** Specify empty states (cause + clear creation CTA), progressive skeletons (`> 400ms` delay inside exact loaded dimensions), and 3-signal inline error states (border cue + icon + plain recovery instruction).
- **`whenNotToUse` Clause:** Every documented component must explicitly state when NOT to reach for it (for example, do not render a modal dialog for simple inline confirmations).

## 5. Anti-Slop Interface Gates

Strip template artifacts before finalizing design tokens or prototypes:
- Remove unprompted blue-purple radial glows, decorative pulsing dots that track no real state, repetitive icon bento mosaics, fake metric deltas (`+12% this week` with no real time-series), and `John Doe` placeholder traps inside empty fields.
- Keep decorative layers inert with `pointer-events: none` and `user-select: none` so graphics never block real controls.
- Validate prototype screens at worst-case edge data (`0`, `1`, `100+` items, long unbroken words) and mobile `390x844` width before implementation.
