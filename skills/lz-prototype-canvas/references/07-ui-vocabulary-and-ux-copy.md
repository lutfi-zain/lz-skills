# Stage 07: Visual Vocabulary & Anti-Slop UX Microcopy

Equip human stakeholders and AI agents with a single precise vocabulary for critiquing prototypes visually, paired with clear, idiomatic UI copywriting stripped of mechanical templates.

## 1. Visual & Interaction Vocabulary Index

Use exact visual terms during design critiques and canvas annotations rather than vague labels like "looks weird" or "feels off":

- **Typography & Numbers:** `optical kerning` (pair spacing adjusted by eye), `tracking` (uniform letter-spacing), `leading` (unitless line-height), `measure` (`45-75ch` line length), `tabular nums` (fixed-width digits eliminating table/counter jitter), `x-height` (lowercase height governing perceived font size), `font-synthesis` (disable fake browser bold/italic), `widow` / `orphan` (`text-wrap: pretty` / `balance`).
- **Color & Surface Craft:** `OKLCH` (perceptually uniform lightness/chroma/hue), `gamut clamping` (`C` lowered at constant `L`/`H` inside sRGB before progressive `@media (color-gamut: p3)`), `tinted neutral` (grays subtly biased toward brand hue vs dead `#808080`), `luminance cutoff` (`L > 0.6` light vs `<= 0.6` dark surface heuristic + computed APCA `|Lc|` / WCAG ratio), `concentric radius` (`innerRadius = outerRadius - padding`), `image inset outline` (`1px` transparent black/white inset keeping edges crisp without layout shifts), `optical center` (nudge asymmetric play glyphs visually).
- **Interaction & Motion:** `interruptible transition` (CSS transitions or `visualDuration` springs adapting mid-flight rather than restarting `@keyframes`), `transform-origin` (anchoring popovers to trigger side), `hover intent` (`~100ms` guard + `pointermove` gating + `50ms` touch ghost-event suppression), `warm tooltip window` (`500ms` initial -> `300ms` instant `0ms` sibling hop via `data-instant`), `safe triangle` (directional pointer-angle mask guarding submenu hover paths), `rubber-band curve` (soft resistance past drag bounds).
- **Frontend Engineering & Layout:** `stacking context` (`isolation: isolate` + clean `z-index` scale), `containing block` (`overflow: hidden` ancestors breaking sticky elements), `request waterfall` (sequential blocking fetches solvable with concurrent loaders), `stale-while-revalidate`, `optimistic rollback`, `race condition` (cancel stale requests via `AbortController`), `light dismiss` (`Escape` / outside press), `layout thrashing`, `hit area` (`>= 44x44px` expanded via pseudo-element), `virtualization` (`> 200`-row collections).
- **UI Primitives Disambiguation:** `Tooltip` (hover-only non-interactive caption) vs `Popover` (anchored click panel with controls) vs `Modal / Dialog` (focus-trapping overlay) vs `Drawer` (mobile bottom/edge pull-up sheet); `Badge` (numeric count) vs `Tag` (category/status pill); `Tabs` (filtered views inside one context) vs `Navigation` (separate URL routes).

## 2. UX Microcopy & Anti-Slop Writing Standards

Apply a strict **Two-Half Discipline**: first strip template AI/bureaucratic tells, then write clear product-specific copy grounded in the user's real mental model (`lang` matched cleanly).

### UI Interface Copy Rules
- **Action-Specific Verbs:** Label CTAs with concrete outcomes (`"Save invoice"`, `"Send reminder"`, `"Download PDF"`) instead of generic `"Submit"`, `"OK"`, `"Click here"`, or `"Learn more"`.
- **Actionable Inline Errors:** Pair invalid fields (`aria-invalid` + colocated fix hint) explaining both **why** it failed and **how** to resolve it (`"Enter a valid email containing @"`, never `"Invalid input"` or `"Something went wrong"`).
- **Sentence Case & Persistent Labels:** Write labels, headings, and actions in natural sentence case in HTML/JSX, reserving uppercase strictly for CSS-styled micro-labels (`text-transform: uppercase` + positive tracking). Always keep persistent `<label>` elements visible above fields rather than relying on disappearing placeholder text.
- **Front-Load Scannable Nouns:** Put critical outcome or state first (`"Export ready. Download PDF"` rather than `"Your requested export has completed and is ready to download"`), omit filler politeness (`"Please"`), and replace raw `"None"` / `"0"` gaps with informative next steps.
- **Neutral Naming Parity:** Match navigation routes and settings toggles to user tasks (`"Pause notifications"`, `"Due in 7 days"`) rather than backend implementation terms (`"Enable async webhook relay"`).

### Prose, Docs & README Hygiene (Zero AI Tells)
1. **Replace Stock Templates:** Rewrite `"not just X, but Y"` directly into clear affirmative `Y`; replace costume verbs (`"serves as"`, `"boasts"`, `"leverages"`, `"utilizes"`, `"showcases"`, `"underscores"`, `"fosters"`) with direct concrete verbs (`"is"`, `"has"`, `"uses"`, `"shows"`, `"builds"`); drop vague hype (`"seamless"`, `"robust"`, `"groundbreaking"`, `"game-changing"`, `"tapestry"`, `"landscape"`, `"delve"`).
2. **Concrete Evidence Over Fake Ranges:** Drop fabricated `"from X to Y"` spans, artificial rule-of-three padding, inline `"**Label:** restated..."` bold bullet crutches, empty opening analogies, and unverified metrics (`"10,000+ users"`, `"99.9% faster"`).
3. **Plain Punctuation Parity:** Use ASCII hyphens (`-`), colons (before lists/examples only), commas, and periods across technical prose and JSON manifests cleanly, avoiding em-dashes (`U+2014`) and en-dashes (`U+2013`).

## Completion Criteria

- [ ] Visual reviews, design specs, and canvas annotations use exact unambiguous vocabulary naming observable behavior rather than subjective adjectives.
- [ ] Every UI label, empty state, error hint, button CTA, and prose description follows sentence case, front-loaded clarity, and zero fabricated metrics or template copywriting.
