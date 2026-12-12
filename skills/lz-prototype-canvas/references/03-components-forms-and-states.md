# Stage 03: Component Architecture, Forms & State Parity

Design every shared widget and input surface on the infinite canvas with explicit composability boundaries, dual controlled/uncontrolled contracts, accessible validation timing, and zero-shift loading/empty/error states.

## 1. Component API Architecture & Reusability

- **80/20 Ergonomics & Rule of Three:** Wait until a pattern repeats `2-3` times before extracting a shared primitive. Make common usage a one-liner (`<Button>Save changes</Button>`) via safe defaults (`type="button"`, `variant="primary"`, `size="md"`) while keeping `20%` edge customization accessible through composition.
- **Composition Over Configuration:** Accept JSX `children` (`<Card><CardHeader /><CardBody /><CardFooter /></Card>`) and narrow `header`/`footer` slot props rather than 20-prop config objects (`leftIcon`, `rightIcon`, `footerActions={...}`). Replace boolean flags (`primary`, `large`) with typed enums (`variant`, `size`).
- **When to Use Compound Components:** Extract root Context + sub-parts (`Select.Root`, `Select.Trigger`, `Select.List`) ONLY when multiple parts share implicit state, slots reorder across callers, or DOM wrapping varies; keep simple `1-3` prop components flat. Compose event handlers safely: invoke caller `onClick?.(e)` before checking `!e.defaultPrevented` to mutate context state.
- **4-Tier Customization Stack & Platform Parity:**
  1. `variant` semantic token mapping
  2. `size` scale mapping
  3. `className` merge override (`cn(...)`)
  4. `asChild` polymorphic `Slot` (omitting `type="button"` when `asChild` delegates to `<a>`/`Link`).
  Always forward `ref` to the DOM element and spread `{...props}` (`aria-*`, `data-*`) using standard HTML naming (`disabled`, `open`, `onOpenChange`) and positive booleans (never `isNotOpen`).
- **Visual & State Parity:**
  - *Dual State:* Support both `defaultValue` (uncontrolled) and `value` + `onChange` (controlled, passing full event objects).
  - *Loading Skeleton Parity:* Render `<Row loading />` inside the real component geometry (exact padding, `gap`, optional subtitles, and full `line-height` bar height) rather than mismatched external placeholders.
  - *Avatar & Permission Parity:* Fix outer avatar wrapper dimensions (`flex-shrink: 0`) so missing/`404` fallbacks occupy the exact loaded box; keep read-only/disabled rows aligned beside editable rows; wrap fragile sub-trees in `<ErrorBoundary>`.

## 2. Forms & Input Engineering

- **Semantic Labels & Controls:** Pair every field with `<label for="id">` or wrapping `<label>` (never placeholder-only inputs). Wrap `<input type="checkbox|radio">` + label text + gap inside a single `<label class="row">` so clicking the gap toggles selection cleanly. Always use native `<button>` and `<form onSubmit>` (plus `Cmd+Enter` / `Ctrl+Enter` calling `e.currentTarget.form?.requestSubmit()` inside `<textarea>`).
- **Coarse-Pointer Anti-Zoom (`>= 16px`):** Force `font-size: 16px` (`1rem`) on all `input`, `textarea`, and `select` elements whenever `(pointer: coarse)` matches (only shrink under `@media (pointer: fine)`; never gate on viewport width like `md:text-sm` because tablets zoom!). Never block browser zoom with `user-scalable=no`.
- **Native Types, Autofill & Wheel Safety:** Apply accurate `type` (`email`, `password`, `tel`, `url`, `search`), `inputmode` (`numeric`, `decimal`), `enterkeyhint`, and standard `autocomplete` (`username`, `current-password`, `new-password`, `one-time-code`). Restrict `autocomplete="off"` + `spellcheck="false"` + `data-1p-ignore`/`data-lpignore="true"` strictly to non-credential fields (search, slugs, API keys). Never step unfocused `<input type="number">` values on mouse wheel scroll.
- **Focus & Input Overlays:** Keep `:focus-visible` outline visible (`outline: 2px solid; outline-offset: 2px`). Autofocus modal opening fields ONLY on fine pointers (`window.matchMedia('(pointer: fine)').matches`). Position prefix/suffix icons `position: absolute` inside `<input>` padding (`pointer-events: none` on decorative icons; clear/reveal buttons call `e.preventDefault()` on `mousedown` to avoid losing keyboard/focus, refocus input, and remain Tab-reachable).
- **Validation Timing ("Reward Early, Punish Late"):**
  - Do NOT flash errors on initial typing keystrokes; run first validation on `blur` or `submit`.
  - Once a field displays an error (`aria-invalid="true"` + `aria-describedby` + color + icon + specific fix instruction), validate `onChange` so fixes clear errors immediately.
  - Support real-world inputs (`+` email aliases, international characters, trimmed whitespace) and match schema `maxLength`. Guard `Enter` submit during IME composition (`e.isComposing || e.keyCode === 229` + `5ms` Safari `compositionend` buffer).
- **Layout-Stable Submission & Formatting:** Reserve error slot height under inputs and stack swapping button labels inside `display: inline-grid` (`grid-area: 1 / 1`, inactive hidden) so buttons never jump width (`Save` -> `Saving...`). Guard single-flight submits (`disabled={isSubmitting}` inside `try...finally`), delay visible button spinners `~150ms` (holding `>= 300ms` once shown to prevent micro-blinks), confirm destructive actions via clear dialog (`Delete <item>`, separated from safe choices), prefill known data, and format metrics/dates via `Intl.NumberFormat`, `Intl.DateTimeFormat`, `Intl.RelativeTimeFormat`, and `Intl.PluralRules`.

## 3. Core Component Contracts & Multi-State Matrix

Design every interactive surface explicitly around its non-happy paths:
- **Tooltip vs Popover vs Dialog:** `Tooltip` holds brief non-interactive labels (`<a>`/`<button>` forbidden); `Popover` handles anchored click menus/actions; `Dialog`/`Modal` traps Tab focus, marks background `inert`, closes on `Escape`, and returns focus to its trigger (use bottom `Drawer` on mobile viewports).
- **Badge vs Tag vs Tabs vs Accordion:** `Badge` indicates numeric count; `Tag` denotes category or status (`"New"`); `Tabs` switch filtered views of the same resource (never URLs -> sidebar/nav handles routes); `Accordion` folds stacked secondary info without cross-panel comparison.
- **Toast Timing & Hold Tracking:** Display info toasts for `4000ms`, action/Undo toasts for `6000ms` (`<= 2s` is too fast), deduplicate rapid bursts by `id`, never pass `Infinity` to `setTimeout`, and pause/resume remaining time via an explicit hold `Set` tracking `"hover" | "focus" | "press" | "hidden" | "blurred"`. Always use fixed-position toasts and banners rather than injecting alerts into normal document flow.
- **Teaching Empty & Error States:** Never ship `"No items"` or raw `TypeError` boxes. Empty states show headline + cause + `1` primary creation action sized near the populated view (`Query + Clear filters` for empty search); API errors preserve typed user input, state the concrete failure in human words, and provide a `Retry` button.
- **Complete Route Edge Coverage:** Every primary app flow on the infinite canvas must explicitly illustrate `default`, `empty (0 items)`, `loading (> 400ms skeleton)`, `error`, `disabled/read-only`, and `overflow (100+ items / long strings)` views.

## Completion Criteria

- [ ] Shared UI components avoid boolean/config-prop bloat, forward `ref`/`{...props}`, and preserve dual controlled/uncontrolled plus skeleton/fallback geometry parity.
- [ ] Forms enforce coarse-pointer `>= 16px` input sizing, blur-then-onChange validation, IME-safe submission locks, zero vertical/horizontal jump slots, and `Intl.*` formatting.
- [ ] Every application view on the canvas defines explicit empty, loading (`> 400ms`), error recovery, disabled, and dense (`100+`) states.
