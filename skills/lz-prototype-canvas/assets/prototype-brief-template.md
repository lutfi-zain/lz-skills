# Prototype Discovery & Infinite Canvas Brief Template

Complete this brief after the user interview and before assembling multi-screen infinite canvas frames.

## 1. Product Truth & Surface Mode
- **Project Name:** `<Project>`
- **Primary Visitor Mode:** `<Operate | Read | Persuade | Experience>`
- **Core Job & Demo-Day Proof:** `<Single observable outcome users must complete end-to-end>`
- **Audience & Scene:** `<Who uses this, on which device, and under what ambient light condition>`
- **Anti-Goals / Leave Untouched:** `<What must never appear or break existing behavior>`

## 2. Visual Direction & System Contract
- **Theme Rationale (Light vs Dark):** `<Physical scene justification>`
- **Color Strategy:** `<Restrained (neutral + 1 accent) | Committed | Full palette>` in OKLCH sRGB gamut (`>= 4.5:1` / `>= 3:1`)
- **Typography Scale (5 Steps):** `<xs, sm, base, lg, xl>`, `tabular-nums` for metrics/prices/dates, constant weight on hover
- **Corner & Elevation Geometry:** `<Uniform concentric radii OR 0-radius beveled geometry; subtle shadow or 1px border, never both>`

## 3. Worst-Case Content Ranges & State Matrix
| Entity / Surface | `0` Items (Empty) | `1` Item | `100+` Items (Dense) | Async Delay (`> 400ms`) | Error Recovery |
|---|---|---|---|---|---|
| `<Main Table/List>` | `<Cause + 1 primary CTA>` | `<Single item layout>` | `<Sticky header + scroll/pagination>` | `<Sized skeleton matching final box>` | `<3-signal alert + Retry button>` |

## 4. Complete Application Screen Inventory (Canvas Grid Plan)
| ID | Canvas Page | Route / Purpose | Kind | Viewport | Required States | Components |
|---|---|---|---|---|---|---|
| `DS` | `01-design-system` | Token palette, type scale, buttons, inputs, empty/error states | `design-system` | `1440x1500` | `default`, `hover-focus`, `disabled`, `error` | `Button`, `Input`, `Badge`, `Dialog` |
| `D1` | `02-desktop-flows` | `/` Main workspace | `desktop-screen` | `1440x900` | `default`, `empty`, `loading`, `error` | `TopBar`, `FilterTabs`, `DataTable` |
| `M1` | `03-mobile-390px` | `/` Mobile viewport | `mobile-screen` | `390x844` | `default`, `empty`, `overflow-100plus` | `MobileHeader`, `CardList`, `StickyAction` |
| `H1` | `04-handoff-map` | Interactive prototype wiring & component code mappings | `handoff-map` | `1440x900` | `default` | `FlowGraph`, `RouteMatrix` |

## 5. Infinite Canvas MCP Target
- **Adapter Target:** `<figcraft | figma | doop | standalone-html>`
- **Canvas File / ID / URL:** `<path or id>`
- **Verification Gate:** Every canvas page reviewed at 1:1 screenshots (`desktop` + `mobile 390px` + `empty/error`), `validate_canvas_manifest.py` passing (`0` overlaps, `>= 48px` gutter), zero placeholder copy.
