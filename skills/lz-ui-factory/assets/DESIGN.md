---
version: alpha
name: "Example Product Design System"
description: "Single source of truth for primitives, semantic roles, and component boundaries. Generated theme files derive from this front matter."

primitives:
  neutral:
    50: "#fafaf9"
    100: "#f5f5f4"
    200: "#e7e5e4"
    300: "#d6d3d1"
    500: "#78716c"
    700: "#44403c"
    900: "#1c1917"
    950: "#0c0a09"
  accent:
    500: "#2563eb"
    600: "#1d4ed8"
    400: "#60a5fa"
  danger:
    600: "#dc2626"
    400: "#f87171"

modes:
  light:
    surface-page: "{primitives.neutral.50}"
    surface-raised: "#ffffff"
    surface-sunken: "{primitives.neutral.100}"
    content-primary: "{primitives.neutral.900}"
    content-secondary: "{primitives.neutral.700}"
    content-tertiary: "{primitives.neutral.500}"
    border-default: "{primitives.neutral.200}"
    border-strong: "{primitives.neutral.300}"
    accent: "{primitives.accent.600}"
    danger: "{primitives.danger.600}"
  dark:
    surface-page: "{primitives.neutral.950}"
    surface-raised: "{primitives.neutral.900}"
    surface-sunken: "#090807"
    content-primary: "{primitives.neutral.50}"
    content-secondary: "{primitives.neutral.300}"
    content-tertiary: "{primitives.neutral.500}"
    border-default: "#292524"
    border-strong: "#44403c"
    accent: "{primitives.accent.400}"
    danger: "{primitives.danger.400}"

typography:
  display:
    fontFamily: "system-ui, sans-serif"
    fontSize: "2rem"
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: "-0.025em"
  heading:
    fontFamily: "system-ui, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.015em"
  body:
    fontFamily: "system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0em"
  label:
    fontFamily: "system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0em"
  caption:
    fontFamily: "system-ui, sans-serif"
    fontSize: "0.75rem"
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: "0.01em"

rounded:
  sm: "6px"
  md: "10px"
  lg: "14px"

shadows:
  card: "0 1px 2px rgba(0, 0, 0, 0.06), 0 0 0 1px rgba(0, 0, 0, 0.04)"
  popover: "0 10px 28px rgba(0, 0, 0, 0.14), 0 0 0 1px rgba(0, 0, 0, 0.06)"

motion:
  fast: "150ms"
  normal: "220ms"

deprecated:
  # Keep legacy names resolving to approved roles during migration; remove once unused.
  # text-muted: "content-secondary"
---

# Design System

Single source of truth following the `DESIGN.md` specification. Run `scripts/ds-theme.ts` after editing front matter so the active `@theme` CSS or token module stays in sync. Never use primitives directly in components or add per-component `dark:` overrides.

## Surfaces

- **surface-page**: Base viewport canvas behind all layouts.
  - Use: Document background and full-height shell containers.
- **surface-raised**: Elevated cards, modals, sheets, and interactive controls.
  - Use: Primary content containers sitting above `surface-page`.
- **surface-sunken**: Recessed areas for secondary groupings and code/filter wells.
  - Use: Inset toolbars, table headers, and empty-state wells.

## Content

- **content-primary**: Default readable copy and headings (`>= 4.5:1` on all surfaces).
  - Use: Page titles, body prose, primary labels, and active values.
- **content-secondary**: Supporting text and descriptions (`>= 4.5:1` on `surface-page` and `surface-raised`).
  - Use: Helper copy, table sublabels, and secondary descriptions.
- **content-tertiary**: Short metadata, placeholders, and non-prose chrome.
  - Use: Input captions, step counters ("Step 2 of 4"), and timestamps.
  - Avoid: Multi-line paragraphs or essential instructions. Contrast is too low for sustained reading; use `content-secondary`.

## Borders and Accents

- **border-default**: Hairline structural dividers and input outlines.
  - Use: Row separators, card edges, and resting form controls.
- **border-strong**: Focused controls, active dividers, and high-emphasis outlines.
  - Use: Keyboard focus rings and selected container edges.
- **accent**: Single primary interactive emphasis per view.
  - Use: Primary action buttons, active tab indicators, and focus accents.
- **danger**: Irreversible destructive actions and inline validation errors.
  - Use: Delete confirmations, error banners, and invalid field borders.

## Components

Reusable system components live in:

- `components/ui`

Each reusable component carries a co-located `<name>.meta.ts` file checked by `scripts/ds-validate.ts`.
