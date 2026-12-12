# Stage 01: User Prototype Interview & Exploratory Prototyping

Apply deliberate pre-build friction before drawing screens or writing boilerplate UI. Separate **what the product must solve**, **which surface mode dominates**, and **how multi-direction prototypes explore open layout/interaction bets** before freezing the infinite canvas.

## 1. Selective Friction & Pre-Build Interview Protocol

AI code generation drops implementation cost toward zero, creating a trap where unexamined ideas ship with shallow UX. Re-inject structured friction during scoping while keeping mechanical research fast:

### Interview Mechanics
1. **No premature verdict:** Open immediately with Question `1` rather than praising or prematurely scaffolding code.
2. **One question per turn:** Ask a single focused question alongside a concise (`1-2` line) recommended answer example so the user can accept, modify, or push back crisply.
3. **Sequential 4-Phase Clarification (2 to 15 questions max):**
   - **Phase A (Problem & Named User):** Who experiences the recurring pain (a specific role/person with real context, never "everyone") and what clumsy workaround do they do today?
   - **Phase B (Primary Outcome & Surface Mode):** What single concrete outcome proves value within `3-5` steps on first run? Classify the dominant **Visitor Mode** for each surface:
     - `Operate` (dashboards, editors, workflows, back-office tables): clarity, keyboard/touch speed, zero layout shift, and familiar patterns beat decoration.
     - `Read` (docs, articles, public portals, invoices, reports): scannable hierarchy, comfortable `~65ch` measure, typography contrast.
     - `Persuade` (landing pages, pricing, onboarding conversion): sharp positioning, authentic proof, direct CTA path.
     - `Experience` (portfolios, showcases, spatial explorers): artifact leads the viewport while chrome stays minimal.
   - **Phase C (Content Ranges, Hostile Data & States):** Identify minimum (`0` empty, `1` item), typical, and extreme (`100+` items, long strings, missing media, timeouts) ranges plus every non-happy state (`first-run`, `loading > 400ms`, `error`, `disabled`, `offline`) and light/dark usage scene.
   - **Phase D (Must-Remain-Untouched & Distribution):** Hard constraints, compliance/localization needs, target viewports (`desktop`, `mobile 390x844`), and non-goals explicitly excluded from MVP.
4. **Anti-Dodge Pushback & Fatal Gap Stop:** Challenge vague answers immediately ("better UI" is not a switch reason; "everyone" is not a buyer). If no specific user or genuine value delta exists, pause UI exploration until resolved.
5. **Confirm Brief (`prototype-brief-template.md`):** Output a compact brief capturing the `1`-sentence product truth, core workflow path, surface mode, worst-case state matrix, complete screen inventory, and non-goals before drawing the infinite canvas.

## 2. Exploratory Multi-Variant Prototyping Harness

When visual direction, density, or interaction layout remains undecided after the interview, run a structured throwaway prototype round before locking the design system canvas:

### Six Hard Rules
1. **Isolated throwaway path:** Place prototype variants in an isolated dev route (`/proto/<slug>`) or standalone `.html` preview imported by zero production modules. Never pollute production components with variant flags.
2. **Real tokens + worst content:** Use real fonts, tokens, and realistic hostile data (longest titles, broken avatars, `1` vs `40+` rows, empty states), never `Lorem ipsum` or `John Doe`.
3. **Diverge on named axes (`3` default, cap `5`):** Give every variant a descriptive name tied to an explicit axis (`Density`, `Navigation Topology`, `Workflow Split`), never `"Option A/B/C"` or accent-color-only tweaks.
4. **Full interactivity & neutral chrome:** Controls and variant pickers must use live interactive states inside neutral harness chrome (`rgba(10,10,10,0.82)` pill or standalone control bar) that never borrows project brand colors.
5. **Compare 1:1 full size, zero swap transition:** Show one full-viewport variant at a time with instant unmount/remount swaps (`?v=N` URL state, keyboard `1..N`, `ArrowLeft`/`ArrowRight`, `R` to replay entrances) rather than shrunken side-by-side thumbnails.
6. **Decision is the durable artifact:** Record both the chosen direction and why rejected directions lost before deleting throwaway prototype routes.

## 3. Parameter Dials, Cross-Variant Mixing & Pattern Labs

- **Live Parameter Tuning (`tune` mode):** Expose uncertain numeric values (`duration`, `stagger`, `blur`, `radius`, `gap`) via standard slider/bezier controls paired with a `0.25x / 0.5x / 1x` playback multiplier. Mutate CSS custom properties directly on the prototype root (`root.style.setProperty(...)`) rather than React/framework state so UI slider drags never induce component re-render stutter, and include a one-click config string copier.
- **Cross-Variant Mix Matrix (`mix` mode):** When feedback spans multiple directions ("Layout of A with filters from B"), lock the base direction, isolate observable UX differences (drop items conflicting with base axis), present a concise table capped at `<= 8` rows (`Feature | Has it | Base today | Add / Add as switcher`), then build one `<Base>+` hybrid appended beside the pure originals. Offer `Add as switcher` only when both end-user modes have natural `2`-word labels.
- **Parameterized Generator Labs (`/lab/<slug>`) & Curation Grids:** After two failed rounds of freeform visual prompting, switch to a deterministic generator driven by a seeded PRNG (`mulberry32(seed)`: click canvas to advance seed, live sliders updating immediately, **Save** writes exact JSON config + artifact to disk) OR generate `20-50` distinct thumbnails on one numbered grid, curate winners in rounds, and freeze concrete style tokens from the survivors.

## Completion Criteria

- [ ] Prototype brief is confirmed from the interview with zero unverified placeholder content, clear visitor mode (`Operate`/`Read`/`Persuade`/`Experience`), and worst-case `0`/`1`/`100+` ranges.
- [ ] Any open UI/UX direction ambiguity was resolved with isolated interactive variants (`3..5`) and explicit winner + rejection rationale before building the full multi-screen infinite canvas.
