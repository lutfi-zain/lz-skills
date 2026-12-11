# Pillar 05: Frontend Craft, State Integrity & Interaction Polish

Build user interfaces that eliminate unnecessary re-renders, protect layout stability across loading states, behave cleanly over keyboard and touch, and never degrade on constrained viewports.

## 1. Async Data Flow & State Architecture

- **Eliminate Async Waterfalls:** Fetch independent API payloads concurrently (`Promise.all()`) in route loaders or server components rather than blocking behind sequential `await` chains.
- **Compute Derived State Inline:** Calculate filtered totals, formatted badges, and derived labels synchronously during render instead of syncing state through redundant `useEffect` passes that trigger double renders.
- **Split High-Frequency vs Static Context:** Isolate rapidly updating state (keystrokes, active hover indices, cursor coordinates) from low-frequency session/auth state so background components do not re-render on every input event.
- **Resource Lifecycle Cleanup:** Unsubscribe every global `window`/`document` event listener, interval timer, `AbortController`, and media subscription inside cleanup hooks before unmount.
- **Direct Imports Over Heavy Barrels:** Import heavy client dependencies selectively or split rarely used routes/charts dynamically to protect first-paint bundle size.

## 2. Interaction Correctness & Keyboard Parity

- **100% Keyboard Reachability:** Every action reachable by mouse hover or click must work via `Tab`, `Enter`/`Space` activation, and `Escape` dismissal for overlays/dialogs.
- **Focus Integrity:** Keep visible `:focus-visible` rings intact (never strip `outline: none` without a high-contrast replacement). Trap focus intentionally only inside open modal dialogs and restore focus back to the trigger button on close.
- **No Hover-Only Secrets:** Never hide critical explanatory data or mandatory actions exclusively behind hover states. Treat hover as a progressive enhancement on fine pointers while keeping click/tap triggers (`View Details`, info buttons) directly accessible on touch and keyboard.
- **Real Disabled Semantics:** Disabled buttons must communicate disabled state visibly and prevent accidental double submissions.

## 3. Motion Restraint & Micro-Interaction Craft

- **Purposeful Motion Only:** Move elements solely to communicate state change, spatial continuity, or tactile confirmation. Keep interactive product transitions brisk (`100-300ms`; exits slightly shorter than entrances) using `ease-out` curves for entering overlays and smooth curves for on-screen shifts. Avoid `ease-in` on UI entrances or presses.
- **GPU-Composited Properties Only:** Animate `transform` and `opacity` (plus brief color/border shifts on hover). Never apply `transition: all` or animate layout-triggering geometry (`width`, `height`, `top`, `left`, `margin`).
- **Tactile Press & Interruptibility:** Subtle press feedback at `scale(0.97)` on deliberate buttons (skip scale bounce on high-frequency typing or repetitive rows). Prefer interruptible CSS transitions/springs over fixed restart-from-zero `@keyframes` on rapidly toggled UI.
- **Reduced Motion Parity:** Wrap positional animations inside `@media (prefers-reduced-motion: reduce)` checks, preserving clean opacity fades while dropping spatial travel and decorative movement.

## 4. Layout Stability & Progressive Feedback

- **`> 400ms` Skeleton Delay:** Avoid flashing skeleton loaders for instant `< 400ms` cache hits. Size skeletons identically to their loaded containers (`width`, `height`, `aspect-ratio`) so async arrival causes zero Cumulative Layout Shift (`CLS = 0`).
- **Fixed-Width Confirmation States:** Reserve consistent width or crisp state markers on copy/submit buttons (`"Copy Prompt"` -> `"Copied"`) so inline layout does not hop when labels swap.
- **Actionable 3-Signal Validation:** Present inline errors using border accent + explicit icon + plain instructions explaining how to fix the field rather than relying on color alone or generic alert popups.
- **Honest Loading, Empty & Error States:** Explain why a list is empty with one primary creation button, name what failed alongside a retry action, and never leave bare blank containers.

## 5. Mobile & Touch Floor (`390x844` Baseline)

- **Hit Target Minimums:** Maintain at least `44x44px` interactive tap targets on touch views (expand compact buttons via negative-inset pseudo-elements without overlapping neighbors).
- **Anti-Zoom Input Floor:** Set editable form inputs to `>= 16px` font-size in touch/coarse-pointer contexts so mobile Safari never auto-zooms on focus.
- **Safe Area & Zero Horizontal Overflow:** Add `env(safe-area-inset-bottom)` clearance to sticky action bars and verify `document.documentElement.scrollWidth <= window.innerWidth` across `390px` viewports.
