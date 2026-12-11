# Decision Board Contract & Zero-Server Workflow

Use `./assets/decision-board-fui.html` alongside `./scripts/validate_decision_json.py` whenever a pillar presents non-trivial architectural choices, database trade-offs, or stack selections.

## Why It Exists

Asking users to choose complex stacks through walls of terminal text hides trade-offs and official reference docs. Meanwhile, `fetch('./decision-data.json')` fails under browser CORS on `file://` URLs. To eliminate manual HTTP server setup completely:
1. Agent generates structured `<pillar>.decision-data.json` containing the user's exact conversation language.
2. `validate_decision_json.py` validates every rule AND (when `--out` is passed) statically embeds the JSON payload directly into `<script id="decision-data" type="application/json">`.
3. User opens the generated `index.html` directly via `file://`, explores trade-offs and official links, locks choices across steps, and pastes the copied prompt back into the agent session.

## CLI Commands (Zero HTTP Server)

```bash
# Validate JSON only (prints errors/warnings, writes nothing)
python3 ./scripts/validate_decision_json.py .factory/decisions/stack.decision-data.json

# Validate AND assemble standalone HTML ready for direct file:// opening
python3 ./scripts/validate_decision_json.py .factory/decisions/stack.decision-data.json \
  --template ./assets/decision-board-fui.html \
  --out .factory/decisions/index.html
```

Always check exit code `0`. If validation fails, `--out` is never written. Fix reported schema, URL, ID, or dash errors first and re-run.

## Key JSON Schema Rules (`schemaVersion: "1.0.0"`)

Inspect `./assets/decision-contract.schema.json` and `./assets/decision-data.example.json` for concrete shape details:
- **`lang` + complete `ui` dictionary:** Translate every `ui` key (`btnDetail`, `btnSelectSingle`, `btnToggleOn`, `promptIntro`, `heuristicKicker`, etc.) into the user's language (`en`, `id`, etc.).
- **Multi-Step Support (`steps[]`, `1..7` steps):**
  - `selectionMode: "single"` requires `minSelect >= 0`, `maxSelect: 1`, and at most one `defaultSelected: true` item.
  - `selectionMode: "multiple"` permits `minSelect: 0..N` and `maxSelect: null` or integer `>= minSelect`.
- **Conditional Step Chaining (`dependsOn` + `itemGroups`):** Step 2+ may specify `"dependsOn": "<earlier_step_id>"` and map every parent `item.id` inside `itemGroups` so choosing a primary stack dynamically displays compatible supporting libraries on the next step.
- **Per-Item Craft:**
  - `id`: kebab-case/snake_case slug (`^[a-z0-9][a-z0-9_-]*$`), unique inside its list.
  - `tags`: `0..5` concise chips (`<= 2` words each).
  - `meters`: `0..4` structured 5-tick evaluation bars (`max: 1..5`, `value: 0..max`).
  - `tooltip`: hover/focus trade-off card containing `1..4` sections with `tone` (`"positive" | "negative" | "neutral"`) and concise bullet points.
  - `description` & `fitRationale`: clear beginner explanation + concrete tie-in to locked PRD/pillar constraints.
  - `bestPractices`: actionable current engineering rules verified from live documentation.
  - `docs`: `>= 1` real, verified `http://` or `https://` documentation links.
- **Strict Typography Rule:** Zero em-dash (`U+2014`) or en-dash (`U+2013`) anywhere inside JSON strings; use `-`, `:`, or commas cleanly.
