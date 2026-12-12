# Stage 06: Zero-CLS Auditing, Stress Testing & Production Polish

Verify every canvas screen and built prototype under hostile real-world data, throttled cold caches, theme flips, and real mobile viewports before sign-off. Never infer readiness solely from clean default mockup screenshots.

## 1. Zero-CLS Auditing & Root-Cause Elimination

- **Audit Conditions:** Measure initial load AND post-interaction responses (`<= 500ms` after user clicks/typing) under cold cache (`cacheDisabled`), throttled network (`Slow 4G` / `3G`), `4x` CPU slowdown, desktop (`1440x900`) and mobile (`390x844`), with OS scrollbars set visible (`scrollbar-gutter: stable` on `html`). Audit visually frame-by-frame to catch blind spots missed by browser `LayoutShift` metrics (`transform` jumps, cross-origin iframes, in-place expansion with no sibling push, text-width jitter).
- **Complete Root-Cause Remediation Checklist:**
  - **Fonts & Media:** Match `@font-face` fallback metrics (`size-adjust`, `ascent-override`, `descent-override`), preload max `1-2` critical `woff2` files, eliminate icon fonts in favor of sized inline `<svg>`, and set explicit `width`/`height` or `aspect-ratio` on `<img>`, `<video>`, `<iframe>`, carousels, and fixed-size avatar boxes.
  - **Async Data & Skeletons:** Reserve loaded heights upfront or match skeleton padding, `line-height` row heights, optional subtitle lines, and item counts to fetched rows (`<Row loading />`). Preserve previous table/list rows during refetches (`keepPreviousData`) rather than flashing back to spinners, use `table-layout: fixed` for column stability, and wrap `<Suspense>`/`lazy()` boundaries in identically sized fallbacks.
  - **Text, Numbers & State Swaps:** Enforce `font-variant-numeric: tabular-nums` on dynamic digits and reserve width (`ch` units or `inline-grid` stacked labels where inactive labels hold `visibility: hidden`) on state-swapping buttons (`Save` -> `Saving...`). Keep `font-weight` and border thickness (`border: 1px solid transparent`) fixed across hover/selected states, reserve 1-line error height under inputs, and mount toasts/banners as fixed overlays rather than shifting document flow.
  - **Viewport & Hydration:** Prefer `svh` for static mobile landing heights (`dvh` strictly for toolbar-tracking overlays), replace `100vw` with `100%`, persist collapsed sidebar state via SSR cookie, initialize dark/light theme via synchronous blocking `<head>` script before first paint, preserve reading offset during chat/feed prepends via `scrollHeight` deltas, and keep sticky header flow height fixed (animate inner content via `transform`).

## 2. Worst-Case UI Stress-Testing (`Break-UI`) Catalog

Inspect frontend schemas (`Zod`/API types/`maxLength`) and verify mismatches against backend DB limits, then systematically inject extreme values across all `9` families:

1. **Identity & Names:** `1`-char name (`"A"`), `60+`-char compound surname (`"Bartholomew Constantinopolous-Fitzwilliam III"`), multi-emoji Unicode, `"null"`, SQL/JSON-like strings.
2. **Email & Contact:** `+` subaddressing (`alice+billing@sub.enterprise.co.id`), `64`-char local part + long domain breaking badge/cell layouts.
3. **Titles, Descriptions & Injection:** Long unbroken URLs/hashes/UUIDs needing `overflow-wrap: break-word` + `min-width: 0`, whitespace-only `"   "` / `"Untitled"` preventing `0px` collapse, literal HTML/markdown (`<script>alert(1)</script>`) escaping safely via text rendering (`zero` `dangerouslySetInnerHTML`), embedded newlines in single-line inputs, and `2,000`-char pasted copy clamping smoothly with an expand toggle.
4. **Numbers & Currency:** `0` items (avoid `0/0` -> `NaN%`), `1` item (`Intl.PluralRules` singular copy), `1,284` separators + `1,000,000+` pill compaction via `Intl.NumberFormat`, huge currency sums overflowing columns, negative values breaking across lines or missing color cues, float drift (`0.1 + 0.2`), out-of-range percentages (`-3%`, `142%`), `null`/`undefined`, and locale formatting (`de-DE` `.` vs `en-US` `,`).
5. **Collections (`0` / `1` / `pageSize+1` / `100+` / `1000+`):** Empty state CTA, single-item grid balance, off-by-one pagination edges, virtualized scrolling above `~200` rows (`@tanstack/react-virtual` or pagination), asymmetric tall cards stretching siblings, identical titles without secondary disambiguators, and cropped scroll containers needing fade/scrollbar hints.
6. **Time & Dates:** `"just now"` for `0s`, `Intl.RelativeTimeFormat` switching cleanly to `Intl.DateTimeFormat` past ~7 days, future offsets (`"in 3 days"` rather than `"-3 days ago"`), epoch-`0` (`1970-01-01`) missing-null guards, timezone midnight date flips, and multi-day hour rollups.
7. **Media & Assets:** `404` broken avatar image swapping seamlessly to deterministic initials fallback of identical container box, `4000x200` vs `200x4000` aspect stress under `object-fit: cover`, dark logos invisible on dark surfaces.
8. **Permissions & State Matrix:** Simultaneous `active`/`pending`/`expired`/`suspended` badge width balance, disabled row parity vs editable rows, current user marked `"You"` with self-removal prevented, and human-readable API failure panels with `Retry`.
9. **Hostile Environments:** `320px` minimal width, narrow `280px` embedded panes, `2560px` ultrawide measure caps, `200%` browser text zoom (testing against fixed `px` height clipping), dark theme inversions, `dir="rtl"` logical insets/flipped icons, and coarse-pointer interaction with hover hidden controls.

## 3. Triage Priority Ladder, Review Verdicts & Hardware Sign-Off

### Review Triage Order (Fix Highest Impact First)
`1.` Interaction correctness (mouse/keyboard/touch/focus/timers) -> `2.` Accessibility floor -> `3.` Layout stability (`CLS = 0`) -> `4.` Motion discipline -> `5.` Spacing & visual hierarchy -> `6.` Typography & measure -> `7.` Surfaces, depth & dark parity -> `8.` Component API hygiene -> `9.` Bundle & list performance (`>200` rows virtualized, dynamic heavy deps, `setState` banned inside scroll/pointermove/`rAF`) -> `10.` Final optical & token polish.

### Instant-Flag Escalation Triggers (13 Mechanical Defects)
Immediately flag and repair any occurrence of: `transition: all` (`transition-all`), hover-only essential actions, unlabeled icon buttons, animating `width`/`height`/`margin`/`padding`/`top`/`left`, `ease-in` on entrances/hover/press, motion on `Cmd+K`/keyboard shortcuts/`100+` daily flows, dynamic numbers missing `tabular-nums` or reserved slots, inputs `< 16px` on coarse pointers (including `md:text-sm` traps), arbitrary `z-index: 9999`, mismatched icon stroke weights or blurry scaled rasters, `font-weight` changing on hover/selection, unvirtualized `> 200`-row or unbounded collections, and moving UI omitting `prefers-reduced-motion`.

### Verdicts, `9`-Lane Pre-Launch Audit & Verification Discipline
- **Verdict Criteria:** Use **Blocked** (or **Not yet** pre-launch) whenever any defect excludes a user group, breaks a first-session flow across devices, leaks debug/devtools (`Leva`, `ReactQueryDevtools`, `/proto/*`, `/lab/*`, `console.log`, secrets/localhost leaks), or triggers an escalation item; **Approve with changes** for fixable polish issues; **Ship / Ship it** only when checks are clean across all `9` audit lanes (`A` Accessibility, `B` Performance, `C` Mobile, `D` Forms, `E` Stability & States, `F` Motion, `G` Theming, `H` Content & Leftovers, `I` Marketing/SEO/OG/robots).
- **Frame-by-Frame Motion & Hardware Verification:** Scrub tricky animations at `0.1x-0.25x` playback speed to audit easing curves, causality (`handler` vs delayed `scheduled` timers), long frames, and exit parity (`10-15` rapid toggles mid-flight). For launch sign-off, verify directly on real physical phone hardware over LAN IP (`Safari Web Inspector` / Android remote inspect) covering software keyboard resizing, safe areas, real Dark/Light theme flips mid-modal, `Slow 3G` / `Offline` retention, and VoiceOver keyboard-only journeys.

## Completion Criteria

- [ ] Infinite canvas frames explicitly map `empty`, `loading`, `error`, `disabled`, and `overflow-100plus` states, verified zero-CLS at cold cache/throttled speeds.
- [ ] All `9` hostile `Break-UI` categories and `13` instant-flag triggers pass review with zero `BLOCKER` or leaked placeholder/dev artifacts.
