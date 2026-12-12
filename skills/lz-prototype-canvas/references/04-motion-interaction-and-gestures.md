# Stage 04: Motion Grammar, Interaction Mechanics & Gestures

Animate only to convey state changes, spatial continuity, tactile response, or visual steadiness. Keep frequent workflows instantaneous and preserve continuous physical interruptibility across clicks, hovers, keyboard navigation, and touch drags.

## 1. Frequency Gate & Motion Budgets (`0ms` vs Product Transitions)

- **Skip Animation When:** Actions occur `100+` times daily (`Cmd+K` palette, dense tab switching), fire from **keyboard input/shortcuts**, highlight list/menu rows on hover (`0ms` prevents pointer lag), rest already visible at initial paint (`initial={false}` on route mounts), or swap global Light/Dark themes (temporarily disable transitions during theme flips).
- **Exact Duration Scale (Product UI `<= 300ms`):**
  - Hover, active press scale (`0.97`, never `< 0.95`), shadow/color shift: `100-150ms` (`150ms` baseline).
  - Tooltip fade + `scale(0.97)`: `~125ms` open / `~100ms` close (`0ms` inside `300ms` warm window).
  - Popover / dropdown (`scale(0.95)` + `translateY(-4px)`): `150-200ms` open / `20-30%` faster exit.
  - Modal / dialog (`scale(0.95-0.97)` + fade) & Toast (`16px` translate + fade): `200-250ms` enter / `150-180ms` exit.
  - Drawer / sheet (`translate`): `250-300ms` standard (`500ms` full-width iOS sheet curve).
  - Page transition ceiling: `300-400ms`; list stagger: `30-50ms` per item capped at `<= 400ms` total.
  - Icon swap cross-fade: `~300ms` (`cubic-bezier(0.25, 0.1, 0, 1)`) scaling `0.3 -> 1` with `blur(3px) -> 0` or `visualDuration: 0.35, bounce: 0` spring.

## 2. Easing, Springs & GPU Compositing Invariants

- **Easing Rules:** Use `ease-out` curves for entering overlays and responsive controls (`cubic-bezier(0.32, 0.72, 0, 1)` primary UI/sheet curve; `0.23, 1, 0.32, 1` quint; `0.19, 1, 0.22, 1` expo). Reserve `ease-in-out` for on-screen resizing/moving; use `linear` solely for spinners, marquees, and hold-to-confirm rings. Never apply `ease-in` on entrances, hovers, or presses (only `<= 150ms` exits paired with `ease-out` entrances).
- **Velocity-Preserving Springs:** Configure springs via `{ type: "spring", visualDuration, bounce }` (`0.5` default / `0.3` quick snap-back, **`bounce: 0` default**; never pass `duration` on release velocity throws because `duration` ignores exit momentum, and cap optional settle bounce strictly `<= 0.2` only when elements stay inside the viewport).
- **Compositor Allowlist:** Animate exclusively `transform` (`translate`, `scale`, `rotate`) and `opacity` (plus `clip-path`, or short color/shadow hover transitions). **Ban** `transition: all` and animating `width`, `height`, `padding`, `margin`, `top`, `left`. Keep `filter: blur()` `< 20px` (typical `2-3px`). Never mutate React state or ancestor CSS variables per animation frame (drive via refs, WAAPI, or `MotionValue`). Apply `will-change: transform` sparingly only to fix observed 1px Safari GPU handoff shifts.
- **Anchored Origins & Paired Layers:** Scale popovers/menus/tooltips from their trigger anchor (`transform-origin` matching opener side, never center), never enter panels from `scale(0)` (`0.95-0.97` floor), keep backdrop fades synced to dialog/drawer timing, pause off-screen loops via `IntersectionObserver`, wrap hover animations inside `@media (hover: hover) and (pointer: fine)` targeting a child inside a static hit parent, and honor `prefers-reduced-motion: reduce` (`<= 200ms` opacity/color swap, zero spatial travel/loops).

## 3. Interruptible Transitions, Hover Intent & Menu Mechanics

- **Zero Blocked Input:** Delete `isAnimating` / disabled-during-transition locks. State toggles immediately on click; elements remain mounted (`data-starting-style` / CSS `@starting-style` transitions or velocity springs, never `@keyframes` on toggleable/gesture UI!). Use `AnimatePresence mode="popLayout"`/`"sync"` rather than `"wait"`, cancel stale close timers on re-open, and set `pointer-events: none` on fading backdrops the moment close starts.
- **Tooltip Provider State Machine:** Delay first tooltip `500ms`; mark subsequent sibling hovers inside a `300ms` warm window with `data-instant` (`0ms` delay AND `0ms` transition); close in `~100ms` (also close on trigger click or scroll); ignore mouse hover events for `50ms` after touch `pointerup`; bridge small toolbar gaps via padding or `::after` instead of dead margins.
- **Menus, Context Menus, Submenus & Hover Cards:**
  - Open primary mouse menus (`button === 0 && !ctrlKey`) on `pointerdown` (`e.preventDefault()`), touch/pen on `click`, context menu on `500ms` touch long-press (`10px` slack), and prevent initial press-release misfires (`<= 10px` movement guard or `200ms` cooldown).
  - Highlight menu rows on `pointermove` (mouse only, never idle `pointerenter`), enable `1000ms` multi-char typeahead, and guard diagonal submenu crossings with a pointer-angle **safe triangle** (throttled `50ms`, widened `15 deg`, `pointer-events: none` on parent rows while aimed toward submenu; never flat grace timers).
  - Hover cards: `600ms` resting delay (resetting on `movement^2 >= 2`), `300ms` close, ignore clicks for `500ms` after open. Dismiss only the topmost overlay layer on outside press or `Escape` (ignoring `Escape` during IME composition).

## 4. Presses, Scrolls & Direct-Manipulation Drag Gestures

- **Press & Repeat Craft:** Show pressed visuals on `pointerdown` (`100ms` timer delay inside scrollable touch lists so scrolls never flash rows), fire on pointer release inside finger contact bounds (`pointer.width`), clear `:active` on `scroll`/`pointercancel`, suppress rapid multi-click selection (`e.detail > 1`), hold-repeat steppers after `400ms` at `60ms` intervals, and apply asymmetric hold-to-confirm (`~2s linear` fill / `~200ms ease-out` drain on early release). Trackpad wheel gestures lock dominant axis and zoom multiplicatively on `ctrlKey + wheel`.
- **6-Step Drag Start Gate:** Trigger drag strictly on (1) primary button without Ctrl, (2) not inside interactive form/no-drag descendants, (3) empty text selection, (4) scrollable sheets not just opened (`< 500ms`) or scrolled at top `< 100ms`, (5) axis threshold crossed (`10px` touch, `2px` mouse, `6px` dense button panels) before perpendicular drift, and (6) locked origin with zero jump.
- **1:1 Tracking, Tension & Release Rules (`dragElastic={0}`, `dragMomentum={false}`):**
  - Apply `transition: none` during active drag, update direct element `transform` `1:1` (`user-select: none` on active drag; clean accidental ranges), add `touch-action: pan-y` on carousels / `none` on custom drag handles.
  - Compute manual resistance: **disallowed directions** cap around `delta / (1.5 + |delta| / 20)`; **boundary stretch** uses rubber-band `(1 - 1 / ((|over| * 0.55) / dim + 1)) * dim` returning via `~500ms, bounce: 0` spring; extend sheet pull-up gaps with `::after { top: 100%; height: 200%; background: inherit; }`.
  - Release evaluates **Distance OR Velocity** cleanly: abort if reversing `>= 10px` from peak drag or returning toward rest; otherwise dismiss on toast (`45px` OR `0.11 px/ms`), sheet (`25%` height OR `0.4 px/ms` avg OR `500 px/s` release skipping idle `~90ms` pause), and match dismiss axis to enter axis. Swallow synthetic clicks for `~300ms` and focus shifts for `~200ms` post-drag.

## Completion Criteria

- [ ] Every animated transition lists explicit GPU properties (`transform`, `opacity`), stays within `<= 300ms` for interactive chrome, sets trigger-side `transform-origin`, and drops travel/loops under `prefers-reduced-motion`.
- [ ] Toggleable UI (dialogs, menus, tabs, drawers, tooltips) stays interruptible mid-flight with zero `isAnimating` input locks and uses shared warm windows + safe-triangle hover guards.
- [ ] Interactive canvas prototypes wire primary flows (`desktop` + `mobile`) with matching spatial entrance/dismissal axes and keyboard `Escape`/`Tab` parity.
