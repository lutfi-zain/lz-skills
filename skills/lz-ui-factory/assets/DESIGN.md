---
version: "1.0.0"
name: "Example Product Design System"
description: "Single source of truth for OKLCH primitives, Light/Dark semantic tokens, typography, spacing, concentric radii, elevation, motion, breakpoints, and component contracts."

primitives:
  neutral:
    0: "oklch(1 0 0)"
    50: "oklch(0.985 0.002 90)"
    100: "oklch(0.97 0.002 90)"
    150: "oklch(0.95 0.003 90)"
    200: "oklch(0.925 0.004 90)"
    300: "oklch(0.87 0.005 90)"
    400: "oklch(0.68 0.006 90)"
    500: "oklch(0.55 0.006 90)"
    600: "oklch(0.45 0.007 90)"
    700: "oklch(0.35 0.008 90)"
    800: "oklch(0.28 0.009 95)"
    900: "oklch(0.215 0.01 95)"
    950: "oklch(0.16 0.008 95)"
  accent:
    100: "oklch(0.95 0.035 258)"
    400: "oklch(0.68 0.16 258)"
    500: "oklch(0.58 0.19 258)"
    600: "oklch(0.51 0.19 258)"
  positive:
    100: "oklch(0.955 0.04 155)"
    400: "oklch(0.735 0.15 155)"
    500: "oklch(0.64 0.155 155)"
    600: "oklch(0.51 0.14 155)"
    900: "oklch(0.27 0.055 155)"
  negative:
    100: "oklch(0.945 0.035 22)"
    400: "oklch(0.72 0.155 24)"
    500: "oklch(0.59 0.185 24)"
    600: "oklch(0.52 0.175 24)"
    900: "oklch(0.27 0.065 24)"
  warning:
    100: "oklch(0.96 0.045 90)"
    400: "oklch(0.81 0.16 86)"
    500: "oklch(0.78 0.165 86)"
    600: "oklch(0.56 0.14 78)"
    900: "oklch(0.29 0.055 82)"

modes:
  light:
    surface-page: "{primitives.neutral.100}"
    surface-raised: "{primitives.neutral.0}"
    surface-sunken: "{primitives.neutral.50}"
    surface-control: "{primitives.neutral.150}"
    surface-inverse: "{primitives.neutral.900}"
    content-primary: "{primitives.neutral.900}"
    content-secondary: "{primitives.neutral.600}"
    content-tertiary: "{primitives.neutral.500}"
    content-on-inverse: "{primitives.neutral.0}"
    content-on-accent: "{primitives.neutral.0}"
    border-default: "{primitives.neutral.200}"
    border-strong: "{primitives.neutral.300}"
    accent: "{primitives.accent.600}"
    accent-hover: "{primitives.accent.500}"
    accent-soft: "{primitives.accent.100}"
    status-positive-bg: "{primitives.positive.100}"
    status-positive-text: "{primitives.positive.600}"
    status-positive-dot: "{primitives.positive.500}"
    status-negative-bg: "{primitives.negative.100}"
    status-negative-text: "{primitives.negative.600}"
    status-negative-dot: "{primitives.negative.500}"
    status-warning-bg: "{primitives.warning.100}"
    status-warning-text: "{primitives.warning.600}"
    status-warning-dot: "{primitives.warning.500}"
  dark:
    surface-page: "{primitives.neutral.950}"
    surface-raised: "{primitives.neutral.900}"
    surface-sunken: "oklch(0.195 0.008 95)"
    surface-control: "{primitives.neutral.800}"
    surface-inverse: "{primitives.neutral.0}"
    content-primary: "{primitives.neutral.50}"
    content-secondary: "{primitives.neutral.300}"
    content-tertiary: "{primitives.neutral.400}"
    content-on-inverse: "{primitives.neutral.950}"
    content-on-accent: "{primitives.neutral.0}"
    border-default: "oklch(0.28 0.008 95)"
    border-strong: "{primitives.neutral.700}"
    accent: "{primitives.accent.400}"
    accent-hover: "{primitives.accent.500}"
    accent-soft: "oklch(0.27 0.065 258)"
    status-positive-bg: "{primitives.positive.900}"
    status-positive-text: "{primitives.positive.400}"
    status-positive-dot: "{primitives.positive.400}"
    status-negative-bg: "{primitives.negative.900}"
    status-negative-text: "{primitives.negative.400}"
    status-negative-dot: "{primitives.negative.400}"
    status-warning-bg: "{primitives.warning.900}"
    status-warning-text: "{primitives.warning.400}"
    status-warning-dot: "{primitives.warning.400}"

typography:
  display:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "-0.025em"
  heading:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  body:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: "0em"
  label:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: "0em"
  caption:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 500
    lineHeight: 1.3
    letterSpacing: "0.005em"
  micro:
    fontFamily: "system-ui, -apple-system, sans-serif"
    fontSize: "0.6875rem"
    fontWeight: 400
    lineHeight: 1.25
    letterSpacing: "0.01em"

spacing:
  1: "4px"
  2: "8px"
  3: "12px"
  4: "16px"
  5: "20px"
  6: "24px"
  8: "32px"
  10: "40px"
  14: "56px"

rounded:
  checkbox: "6px"
  control: "12px"
  tile: "14px"
  well: "18px"
  card: "24px"
  shell: "28px"
  pill: "9999px"

shadows:
  card: "0 1px 2px rgb(0 0 0 / 0.04), 0 0 0 1px rgb(0 0 0 / 0.03)"
  pill: "0 1px 3px rgb(0 0 0 / 0.05), 0 0 0 1px rgb(0 0 0 / 0.03)"
  popover: "0 12px 32px -4px rgb(0 0 0 / 0.14), 0 0 0 1px rgb(0 0 0 / 0.06)"

zIndex:
  dropdown: 100
  modal: 200
  tooltip: 300
  toast: 400

breakpoints:
  mobile: "390px"
  sm: "640px"
  md: "768px"
  lg: "1024px"
  xl: "1280px"
  desktop: "1440px"

motion:
  fast: "150ms"
  normal: "220ms"
  toast: "4000ms"
  ease: "cubic-bezier(0.2, 0, 0, 1)"
  ease-out-quint: "cubic-bezier(0.23, 1, 0.32, 1)"

components:
  button-primary:
    background: "{modes.light.surface-inverse}"
    foreground: "{modes.light.content-on-inverse}"
    radius: "{rounded.pill}"
    height: "44px"
  card-raised:
    background: "{modes.light.surface-raised}"
    radius: "{rounded.card}"
    padding: "{spacing.5}"

deprecated: {}
---

# Design System (`DESIGN.md` v1.0.0)

## 1. Overview (Visual Theme & Atmosphere)
Describe the product's visual register in 2-3 concrete sentences: ground surface temperature, ink contrast, spatial rhythm, and single accent budget (keep 80%+ of each screen quiet neutral so primary data and one dominant action stand out).

## 2. Colors (Palette, Semantic Roles & Contrast)
Consume semantic tokens (`--color-*` / `bg-surface-*`, `text-content-*`, `border-border-*`) exclusively. Flip themes at the root via `color-scheme` and `[data-theme="dark"]` (or native canvas mode variables); never add per-component `dark:` overrides or raw hex values.
- **Surfaces:** `surface-page` (base ground), `surface-raised` (primary cards and controls), `surface-sunken` (recessed trays and wells), `surface-control` (secondary buttons and chips), `surface-inverse` (active indicators and primary CTAs).
- **Content & Verified Contrast:** `content-primary` (`>= 4.5:1` on all surfaces), `content-secondary` (`>= 4.5:1` on `surface-page` and `surface-raised`), `content-tertiary` (short metadata, timestamps, captions; avoid for multi-line prose), `content-on-inverse`, `content-on-accent` (`>= 4.5:1` ordinary text or `>= 3:1` large display).
- **Accent, Status & Theme-Locked Media:** Reserve `accent` for one primary focal area per screen. Pair `status-positive-*`, `status-negative-*`, and `status-warning-*` with icons, arrows, or explicit text labels (never color alone). Isolate surfaces that must remain dark in both modes (e.g., physical payment cards, video frames) behind dedicated tokens rather than `surface-inverse`.

## 3. Typography (Scale, Numerals & Rules)
Load compressed WOFF2 variable fonts (or platform system stack) with `font-optical-sizing: auto` and `font-synthesis: none`.
- **Inverse Tracking & Leading:** Pair large display titles with tight leading (`1.08-1.15`) and negative tracking (`-0.02em` to `-0.03em`); keep body copy near `0em` tracking and `1.45-1.5` leading; open micro labels with `+0.005em` to `+0.01em` tracking.
- **Numeric & Layout Stability:** Apply `tabular-nums` on every currency figure, counter, metric delta, identifier, and timestamp. Keep `font-weight` constant across rest, hover, and active tab states to prevent 1px reflow. Keep touch input text `>= 16px` on `(pointer: coarse)` to avoid mobile focus zoom.

## 4. Layout & Spacing (Grid, Rhythm & Chrome)
Anchor spacing to a 4px base scale (`4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 56px`). Give related elements less space than unrelated groups and set spacing on containers so omitted children leave no holes. Always declare equal-width CSS Grid columns as `repeat(N, minmax(0, 1fr))` so wide children (tables, peeking cards) never stretch tracks or wrap adjacent columns.

## 5. Elevation, Depth & Shapes (Concentric Radii & Layering)
Compute nested corner radii concentrically (`inner = max(0, outer - padding)`): `28px` shell -> `24px` card -> `18px` sunken well -> `14px` nested tile -> `12px` input/control -> `6px` checkbox -> `9999px` pill. Pick one depth cue per surface: hairline borders (`0.5px-0.75px` at `2dppx`, `1px` at `1dppx`) for tables and inputs, layered translucent shadows on light elevated cards, collapsing to `1px` low-opacity white rings in dark mode. Enforce fixed stacking layers: `--z-dropdown: 100`, `--z-modal: 200`, `--z-tooltip: 300`, `--z-toast: 400`.

## 6. Motion & Micro-Interactions (Frequency Gate & Curves)
- **Frequency gate:** `0ms` for high-frequency tab switches and keyboard focus movement; `150ms` (`cubic-bezier(0.2, 0, 0, 1)`) for hover tints, checkbox checkmarks, and press feedback (`scale(0.97)`, never below `0.95`); `220ms` (`cubic-bezier(0.23, 1, 0.32, 1)`) for progress meters, menus, and popovers; `4000ms` (`6000ms` with action) for transient toasts paused on hover/focus.
- **Compositor hygiene:** List exact transitioned properties (never `transition: all`). Under `prefers-reduced-motion: reduce`, strip spatial travel and collapse durations to instant state clarity.

## 7. Components & Interactive States (Contracts & Recipes)
Reusable system primitives live in `src/components/ui/` with co-located `<name>.meta.ts` contracts verified by `scripts/ds-validate.ts`. Include baseline resilience primitives (`InputField`, `Toast`, `EmptyState`, `Skeleton`) alongside domain components from Day 1.
- **Mandatory interactive states:** Every interactive control defines Rest, Hover (`@media (hover: hover)`), Focus-Visible (neutral `2px` `border-strong` ring), Pressed (`scale(0.97)`), and Disabled (`opacity: 0.45`, `cursor: not-allowed`). Form errors require 3 signals (border color + icon + `aria-describedby` message). Empty states render icon + headline + explanation + recovery CTA.

## 8. Responsive Behavior & Accessibility
Breakpoints: `390px` mobile, `640px` sm, `768px` md, `1024px` lg, `1280px` xl, `1440px` desktop. Verify `0px` horizontal overflow at `390px`, switching dense tables to stacked labeled cards via `@container (width < 520px)`. Enforce `>= 44x44px` touch and `>= 40x40px` desktop hit targets, semantic HTML (`<button>`, `<progress>`, `<table>`, `<label htmlFor>`), visible Skip links, and `@media (forced-colors: active)` fallbacks.

## 9. Do's, Don'ts & Agent Prompt Guide
- **DO:** Run `scripts/ds-theme.ts` after editing `DESIGN.md` and `scripts/ds-validate.ts` before finishing. Reuse system primitives (and canvas component instances) instead of raw HTML elements. Keep `1` primary focal accent zone and `<= 2` primary buttons per view.
- **DON'T:** Avoid raw hex values, per-component `dark:` overrides, `font-weight` swaps on hover/active states, `transition: all`, arbitrary `z-index: 9999`, color-only status dots, mismatched nested radii, or binding dark-locked cards/media to `surface-inverse`.
