# Stage 02: Design System Architecture, Visual Physics & Anti-Slop

Construct the entire design system (`DESIGN.md` + reusable primitives) before placing application routes on the infinite canvas. Always detect and conform to the target repository's existing styling architecture (Tailwind v4 `@theme`, CSS Modules, CSS variables, etc.); never inject a competing styling layer.

## 1. Perceptual Color Architecture (`OKLCH` & Display P3)

- **Syntax & Precision:** Express color scales as `oklch(L C H)` or `oklch(L C H / alpha)` (`<= 3` decimals, omit `/ 1`). `L` tracks uniform human lightness (`0..1`), `C` chroma (`0..~0.4`), `H` hue (`0..360`). Keep `<= 10` degrees hue drift across any single tonal ramp (`50..950`).
- **Lightness Guidance & Computed Contrast:** Surfaces with `L > 0.6` typically pair with dark ink; `L <= 0.6` pair with light ink. Because hue and chroma still shift WCAG relative luminance, compute real foreground-to-ancestor contrast ratios across both themes:
  - **WCAG 2.x Floors:** `>= 4.5:1` body/UI text (`14-16px`), `>= 3:1` large text (`>= 24px` regular or `>= 18.66px` bold) and borders/icons/focus rings.
  - **APCA (`|Lc|`) Floors:** `>= 75` (`90` preferred) for body text, `>= 60` for `>= 24px` / `>= 16px` bold labels, `>= 45` for large headings, `>= 30` for disabled states, placeholders, icons, and focus borders.
  - **Brand Dark-Mode Label Exception:** On dark surfaces (`L <= 0.25`), pushing blue/violet link/chip text to APCA `|Lc| 60` (`L ~0.77`) desaturates chroma into pastel. Keep short brand labels/tabs around `>= 6:1` WCAG contrast (`L ~0.66-0.72`) while neutral paragraphs keep `>= 75 |Lc|`.
- **One-Channel Contrast Repair & Gamut Clamping:** Raise or lower `L` only (holding `H` constant, keeping `C` constant unless clamped by `maxC(L, H)`) until contrast clears. Always ship sRGB-clamped `oklch()` as base; layer wide-gamut boosts inside `@media (color-gamut: p3) { ... }` progressively. Note cyan (`H ~195`) hits low sRGB ceilings (`~0.09`), while violets/pinks/greens hold high chroma at different `L` peaks.
- **Tonal Scales & Multi-Hue Equalization:** Linearly interpolate `L` (`~0.97` step `50` -> `~0.22` step `950`), curve chroma bell-shaped (`~30%` maxC at extremes -> `~85%` maxC at `400-500`) instead of translucent grayed-out opacity tints, and equalize `% of maxC(L, H)` across semantic hues rather than identical numeric `C`.
- **Designed Dark Surfaces:** Do NOT invert Light palettes mechanically. Neutrals swap symmetric steps, while elevated dark layers grow slightly brighter (`#09090B` -> `#141517` -> `#1C1D21`) and accent badges/buttons are re-tuned per role (solid low-`L` tints `~0.07 L` above surface instead of murky 15% opacity fills). Tint neutrals subtly toward brand hue; never use dead `#808080`, never tint semantic `Paid`/`Success` green with the same hue as a green brand primary, and style `:disabled` via explicit muted tokens rather than `opacity: 0.4`.

## 2. Typography & Numerical Integrity

- **Formats & Loading:** Serve `woff2` only, preload `1-2` critical above-the-fold fonts with `crossorigin`, set `html { font-synthesis: none; }` so missing bold/italic files fail visibly instead of blurring into fake synthesis, and match fallback stack metrics (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`) calculated from real font metrics. Set macOS antialiasing (`-webkit-font-smoothing: antialiased`) once at root `body`.
- **Scale & Family Cap:** Cap at `1-2` faces (`sans + mono` default for product/docs, `3` absolute max). Define a closed `5`-step modular `rem` role scale (`xs`, `sm`, `base`, `lg`, `xl`), adjacent steps clearly distinct at a squint and page `h1 >= 1.75x` lede size. Use `1` icon set only (`round` caps, stroke weights matched per size, half-pixel grid alignment for `1px` strokes, unioned single paths, `16px` simplified favicon).
- **High-Level OpenType First:** Prefer dedicated CSS (`font-weight`, `font-optical-sizing: auto`, `font-variant-numeric: tabular-nums`, `slashed-zero`, `small-caps`) over low-level `font-feature-settings` (reserve raw tags exclusively for `ss01-ss20`/`cv01-cv99` with explanatory comments). Enforce `tabular-nums` on every price, KPI total, table column, counter, and timestamp.
- **Leading, Tracking & Wrapping:** Use unitless line-height (`1.5-1.6` body, `1.35-1.5` ledes, `1.15-1.2` page headings, `1.05-1.1` display `>= 48px`), tighten heading tracking (`-0.01em` at `24px` down to `-0.03em` / floor `-0.04em` at `>= 48px`), track uppercase labels (`+0.04em` to `+0.08em`) at `11-12px`, keep line length around `~65ch` (`45-75ch`), apply `text-wrap: balance` on `h1-h3` and `text-wrap: pretty` on body copy, and **never** alter `font-weight` on `:hover` or active tabs (swap color/fill/border instead).

## 3. Surfaces, Concentric Geometry, Design System Governance & Anti-Slop Gates

- **Concentric Corner Radii:** Compute nested radii strictly via `innerRadius = outerRadius - padding` (when padding exceeds `~24px`, pick independently; or keep deliberate uniform `0px`/chamfered architectural corners across every surface and chip without mixing round pills onto sharp panels).
- **One Depth Cue Per Surface:**
  - *Light surfaces:* 3-layer crisp shadow (`0 0 0 1px rgb(0 0 0 / 0.05), 0 1px 3px rgb(0 0 0 / 0.05), 0 4px 10px -4px rgb(0 0 0 / 0.05)`) for elevated cards/overlays, reserving `rgba(0,0,0,0.08)` borders for grid/row dividers and inputs.
  - *Dark surfaces:* collapse heavy dark shadows to `1px` white-alpha rings (`rgb(255 255 255 / 0.09)` rest -> `0.14` hover).
  - *Media inset outline:* add `outline: 1px solid rgb(0 0 0 / 0.1); outline-offset: -1px;` (dark: `rgb(255 255 255 / 0.1)`) on screenshots/photos cleanly without border bleed. Use `mask-image` fades rather than solid overlays, and never fade across scrollable lists.
- **Sequential Design System Contract (`DESIGN.md < 150 lines`):**
  1. Single token source (`DESIGN.md` mapping primitive scales -> semantic job roles `--surface-page`, `--surface-raised`, `--content-primary`, `--border-default`, `--accent` + optional `@theme` generator; zero component `dark:` overrides). Merge candidate duplicates within `<= 0.02` OKLCH `L/C` & `<= 10 deg H` or `<= 1px`.
  2. Component specs alongside each primitive declaring **real examples**, **numeric `limits`** (`maxLabelChars`, `maxPerView`), and **`whenNotToUse`** (`when`, `why`, `instead`).
  3. Caller restriction + post-edit check preventing raw hex, arbitrary values, or naked HTML `<button>` drift.
- **5-Step Anti-Slop Design Gate:**
  - **Refuse Category Clichés:** Eliminate gradient-clipped headings, unprompted violet glows, gratuitous kickers/eyebrows above simple headings, repetitive `3`-card icon bento mosaics, glowing ambient blobs, frosted blur over solid dark panels, monospace costumes on non-technical text, emoji UI icons (`rocket`/`sparkles`), `fade-in-up` scroll theatrics on static copy, fake testimonial walls, and invented metrics.
  - **Inject Point of View:** Let real product UI or data lead above the fold, use content-driven asymmetry (`<= 8` columns where helpful), pair illustrations cleanly (`<= 3` colors, shared perspective & light direction), apply `pointer-events: none` / `user-select: none` on decorative layers, and pass the competitor copy-paste test.

## Completion Criteria

- [ ] `DESIGN.md` stays compact (`< 150` lines), separates primitive scales from semantic roles across Light and Dark modes, and clears `>= 4.5:1` / `>= 3:1` WCAG + APCA contrast inside sRGB gamut.
- [ ] Every core component defines `whenNotToUse`, numeric label/view caps, concentric radii or uniform geometry, and single-layer elevation without anti-slop decoration.
- [ ] Design tokens, type specimens, and core states are materialized on the `01 Design System` infinite canvas board before screen composition begins.
