#!/usr/bin/env python3
"""
Validator and standalone spatial HTML map emitter for lz-prototype-canvas manifests.

Validates screen inventory completeness, 2D spatial bounds (overlap & gutter checks),
non-happy state coverage (empty/loading/error), mobile touch floors, accessibility flags,
referential integrity across flows, and dash-free text rules without requiring HTTP servers.

Usage:
    python3 validate_canvas_manifest.py path/to/canvas-manifest.json [--json]
    python3 validate_canvas_manifest.py path/to/canvas-manifest.json --out .factory/canvas/preview.html
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

SUPPORTED_SCHEMA_VERSIONS = {"1.0.0"}
VALID_SURFACE_MODES = {"operate", "read", "persuade", "experience"}
VALID_PROVIDERS = {"figcraft", "figma", "doop", "standalone-html"}
VALID_PAGE_PURPOSES = {
    "design-system",
    "application-flows",
    "mobile-views",
    "states-and-overlays",
    "handoff-map",
    "explorations",
}
VALID_SCREEN_KINDS = {
    "design-system",
    "desktop-screen",
    "mobile-screen",
    "state-sheet",
    "overlay",
    "printable",
    "handoff-map",
}
VALID_STATES = {
    "default",
    "first-run",
    "empty",
    "loading",
    "error",
    "success",
    "hover-focus",
    "disabled",
    "overflow-100plus",
}
VALID_TRANSITIONS = {"instant", "dissolve", "slide-in", "modal-overlay", "drawer"}
VALID_OUTCOMES = {"navigation", "success", "error-recovery", "empty-to-first-item"}
REQUIRED_CANVAS_NON_HAPPY_STATES = ("empty", "loading", "error")
SLUG_RE = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9_-]*$")
ALLOWED_TOP_KEYS = {"schemaVersion", "lang", "project", "targetAdapter", "pages", "screens", "flows"}


def is_non_empty_str(val: Any) -> bool:
    return isinstance(val, str) and len(val.strip()) > 0


def find_decoded_dashes(node: Any, path: str = "root") -> list[str]:
    """Recursively check decoded JSON strings for raw or escaped em/en dashes."""
    hits: list[str] = []
    if isinstance(node, str):
        em = node.count("\u2014")
        en = node.count("\u2013")
        if em or en:
            hits.append(f"{path}: contains forbidden dash (em={em}, en={en})")
    elif isinstance(node, list):
        for idx, item in enumerate(node):
            hits.extend(find_decoded_dashes(item, f"{path}[{idx}]"))
    elif isinstance(node, dict):
        for k, v in node.items():
            hits.extend(find_decoded_dashes(v, f"{path}.{k}"))
    return hits


def rect_intersection_area(a: dict[str, Any], b: dict[str, Any]) -> float:
    ax1, ay1 = float(a["x"]), float(a["y"])
    ax2, ay2 = ax1 + float(a["width"]), ay1 + float(a["height"])
    bx1, by1 = float(b["x"]), float(b["y"])
    bx2, by2 = bx1 + float(b["width"]), by1 + float(b["height"])

    ox = min(ax2, bx2) - max(ax1, bx1)
    oy = min(ay2, by2) - max(ay1, by1)
    if ox > 0 and oy > 0:
        return ox * oy
    return 0.0


def rect_gutter_gap(a: dict[str, Any], b: dict[str, Any]) -> float:
    """Return Chebyshev separation distance between two non-overlapping axis-aligned boxes."""
    ax1, ay1 = float(a["x"]), float(a["y"])
    ax2, ay2 = ax1 + float(a["width"]), ay1 + float(a["height"])
    bx1, by1 = float(b["x"]), float(b["y"])
    bx2, by2 = bx1 + float(b["width"]), by1 + float(b["height"])

    dx = max(0.0, bx1 - ax2, ax1 - bx2)
    dy = max(0.0, by1 - ay2, ay1 - by2)
    return max(dx, dy)


def validate_manifest(path: Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    if not path.is_file():
        return {"valid": False, "errors": [f"File not found: {path}"], "warnings": [], "summary": {}}

    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
    except Exception as exc:
        return {"valid": False, "errors": [f"Invalid JSON: {exc}"], "warnings": [], "summary": {}}

    if raw.count("\u2014") or raw.count("\u2013"):
        errors.append("Raw text contains forbidden em-dash (U+2014) or en-dash (U+2013).")
    errors.extend(find_decoded_dashes(data))

    if not isinstance(data, dict):
        return {"valid": False, "errors": ["Root must be a JSON object."], "warnings": [], "summary": {}}

    extra_top = sorted(set(data.keys()) - ALLOWED_TOP_KEYS)
    if extra_top:
        errors.append(f"Unknown top-level keys: {extra_top}")

    if data.get("schemaVersion") not in SUPPORTED_SCHEMA_VERSIONS:
        errors.append(f"schemaVersion must be one of {sorted(SUPPORTED_SCHEMA_VERSIONS)}")

    lang = data.get("lang")
    if not is_non_empty_str(lang) or len(lang.strip()) < 2:
        errors.append("lang must be a valid language tag (>= 2 chars)")

    project = data.get("project")
    if not isinstance(project, dict):
        errors.append("project must be an object")
    else:
        for req in ("name", "aestheticDirection", "primaryGoal"):
            if not is_non_empty_str(project.get(req)):
                errors.append(f"project.{req} is required")
        if project.get("surfaceMode") not in VALID_SURFACE_MODES:
            errors.append(f"project.surfaceMode must be one of {sorted(VALID_SURFACE_MODES)}")

    adapter = data.get("targetAdapter")
    if not isinstance(adapter, dict):
        errors.append("targetAdapter must be an object")
    else:
        if adapter.get("provider") not in VALID_PROVIDERS:
            errors.append(f"targetAdapter.provider must be one of {sorted(VALID_PROVIDERS)}")
        if not is_non_empty_str(adapter.get("canvasRef")):
            errors.append("targetAdapter.canvasRef is required")

    pages = data.get("pages")
    page_map: dict[str, dict[str, Any]] = {}
    if not isinstance(pages, list) or len(pages) == 0:
        errors.append("pages must be a non-empty array")
    else:
        for idx, page in enumerate(pages):
            p_loc = f"pages[{idx}]"
            if not isinstance(page, dict):
                errors.append(f"{p_loc}: must be an object")
                continue
            pid = page.get("id")
            if not is_non_empty_str(pid) or not SLUG_RE.match(pid):
                errors.append(f"{p_loc}.id must match ^[a-zA-Z0-9][a-zA-Z0-9_-]*$")
            elif pid in page_map:
                errors.append(f"{p_loc}.id duplicate '{pid}'")
            else:
                page_map[pid] = page
            if not is_non_empty_str(page.get("title")):
                errors.append(f"{p_loc}.title is required")
            if page.get("purpose") not in VALID_PAGE_PURPOSES:
                errors.append(f"{p_loc}.purpose must be one of {sorted(VALID_PAGE_PURPOSES)}")
            if "gapPx" in page:
                gp = page["gapPx"]
                if isinstance(gp, bool) or not isinstance(gp, int) or gp < 24 or gp > 400:
                    errors.append(f"{p_loc}.gapPx must be an integer between 24 and 400")

    screens = data.get("screens")
    screen_map: dict[str, dict[str, Any]] = {}
    screens_by_page: dict[str, list[dict[str, Any]]] = {}
    all_states_seen: set[str] = set()
    kind_counts: dict[str, int] = {}

    if not isinstance(screens, list) or len(screens) < 2:
        errors.append("screens must contain at least 2 frames (Design System + primary screen)")
    else:
        for idx, scr in enumerate(screens):
            s_loc = f"screens[{idx}]"
            if not isinstance(scr, dict):
                errors.append(f"{s_loc}: must be an object")
                continue
            sid = scr.get("id")
            if not is_non_empty_str(sid) or not SLUG_RE.match(sid):
                errors.append(f"{s_loc}.id must match ^[a-zA-Z0-9][a-zA-Z0-9_-]*$")
            elif sid in screen_map:
                errors.append(f"{s_loc}.id duplicate '{sid}'")
            else:
                screen_map[sid] = scr

            pid = scr.get("pageId")
            if pid not in page_map:
                errors.append(f"{s_loc}.pageId '{pid}' does not match any page")
            else:
                screens_by_page.setdefault(pid, []).append(scr)

            for req in ("title", "route"):
                if not is_non_empty_str(scr.get(req)):
                    errors.append(f"{s_loc}.{req} is required")

            kind = scr.get("kind")
            if kind not in VALID_SCREEN_KINDS:
                errors.append(f"{s_loc}.kind must be one of {sorted(VALID_SCREEN_KINDS)}")
            else:
                kind_counts[kind] = kind_counts.get(kind, 0) + 1

            if scr.get("surfaceMode") not in VALID_SURFACE_MODES:
                errors.append(f"{s_loc}.surfaceMode must be one of {sorted(VALID_SURFACE_MODES)}")

            vp = scr.get("viewport")
            if not isinstance(vp, dict):
                errors.append(f"{s_loc}.viewport is required")
            else:
                vw, vh = vp.get("width"), vp.get("height")
                if isinstance(vw, bool) or not isinstance(vw, int) or vw < 280 or vw > 3840:
                    errors.append(f"{s_loc}.viewport.width must be integer 280..3840")
                if isinstance(vh, bool) or not isinstance(vh, int) or vh < 240 or vh > 12000:
                    errors.append(f"{s_loc}.viewport.height must be integer 240..12000")
                if kind == "mobile-screen" and isinstance(vw, int) and (vw < 320 or vw > 440):
                    errors.append(f"{s_loc}: mobile-screen viewport.width ({vw}) must be in 320..440px range")

            bounds = scr.get("bounds")
            if not isinstance(bounds, dict):
                errors.append(f"{s_loc}.bounds is required")
            else:
                for bkey in ("x", "y", "width", "height"):
                    val = bounds.get(bkey)
                    if isinstance(val, bool) or not isinstance(val, (int, float)):
                        errors.append(f"{s_loc}.bounds.{bkey} must be a number")
                bw, bh = bounds.get("width"), bounds.get("height")
                if not isinstance(bw, bool) and isinstance(bw, (int, float)) and bw < 100:
                    errors.append(f"{s_loc}.bounds.width must be >= 100")
                if not isinstance(bh, bool) and isinstance(bh, (int, float)) and bh < 100:
                    errors.append(f"{s_loc}.bounds.height must be >= 100")

            states = scr.get("states")
            if not isinstance(states, list) or len(states) == 0:
                errors.append(f"{s_loc}.states must be a non-empty list")
            else:
                for st in states:
                    if st not in VALID_STATES:
                        errors.append(f"{s_loc}.states contains invalid state '{st}'")
                    else:
                        all_states_seen.add(st)

            comps = scr.get("components")
            if not isinstance(comps, list) or len(comps) == 0 or not all(is_non_empty_str(c) for c in comps):
                errors.append(f"{s_loc}.components must be a non-empty list of strings")

            a11y = scr.get("a11y")
            if not isinstance(a11y, dict):
                errors.append(f"{s_loc}.a11y is required")
            else:
                mcr = a11y.get("minContrastRatio")
                if isinstance(mcr, bool) or not isinstance(mcr, (int, float)) or mcr < 4.5 or mcr > 21.0:
                    errors.append(f"{s_loc}.a11y.minContrastRatio must be 4.5..21.0")
                if a11y.get("keyboardNavigable") is not True:
                    errors.append(f"{s_loc}.a11y.keyboardNavigable must be true")
                if a11y.get("reducedMotion") is not True:
                    errors.append(f"{s_loc}.a11y.reducedMotion must be true")
                if kind == "mobile-screen":
                    mtt = a11y.get("minTouchTargetPx")
                    mif = a11y.get("mobileInputFontPx")
                    if isinstance(mtt, bool) or not isinstance(mtt, int) or mtt < 44:
                        errors.append(f"{s_loc}.a11y.minTouchTargetPx must be >= 44 on mobile-screen")
                    if isinstance(mif, bool) or not isinstance(mif, int) or mif < 16:
                        errors.append(f"{s_loc}.a11y.mobileInputFontPx must be >= 16 on mobile-screen")

            if not isinstance(scr.get("readyForDev"), bool):
                errors.append(f"{s_loc}.readyForDev must be boolean")

    # Cross-canvas completeness gates
    if kind_counts.get("design-system", 0) < 1:
        errors.append("Canvas must include at least one 'design-system' screen before application frames")
    if kind_counts.get("mobile-screen", 0) < 1:
        errors.append("Canvas must include at least one 'mobile-screen' (320..440px) frame")
    for req_state in REQUIRED_CANVAS_NON_HAPPY_STATES:
        if req_state not in all_states_seen:
            errors.append(f"Canvas lacks non-happy state coverage for '{req_state}'")

    # 2D Spatial overlap and gutter checks per page
    for pid, page_screens in screens_by_page.items():
        gap_min = page_map[pid].get("gapPx", 48)
        for i in range(len(page_screens)):
            sa = page_screens[i]
            ba = sa.get("bounds")
            if not isinstance(ba, dict) or not all(isinstance(ba.get(k), (int, float)) for k in ("x", "y", "width", "height")):
                continue
            for j in range(i + 1, len(page_screens)):
                sb = page_screens[j]
                bb = sb.get("bounds")
                if not isinstance(bb, dict) or not all(isinstance(bb.get(k), (int, float)) for k in ("x", "y", "width", "height")):
                    continue
                area = rect_intersection_area(ba, bb)
                if area > 0:
                    errors.append(
                        f"Spatial overlap on page '{pid}': '{sa.get('id')}' intersects '{sb.get('id')}' by {area:.0f} px^2"
                    )
                else:
                    gap = rect_gutter_gap(ba, bb)
                    if gap < gap_min:
                        warnings.append(
                            f"Tight spacing on page '{pid}': '{sa.get('id')}' and '{sb.get('id')}' are {gap:.0f}px apart (recommended >= {gap_min}px)"
                        )

    flows = data.get("flows")
    flow_ids: set[str] = set()
    edge_count = 0
    if not isinstance(flows, list) or len(flows) == 0:
        errors.append("flows must contain at least 1 prototype journey")
    else:
        for fidx, flow in enumerate(flows):
            f_loc = f"flows[{fidx}]"
            if not isinstance(flow, dict):
                errors.append(f"{f_loc}: must be an object")
                continue
            fid = flow.get("id")
            if not is_non_empty_str(fid) or not SLUG_RE.match(fid):
                errors.append(f"{f_loc}.id must match ^[a-zA-Z0-9][a-zA-Z0-9_-]*$")
            elif fid in flow_ids:
                errors.append(f"{f_loc}.id duplicate '{fid}'")
            else:
                flow_ids.add(fid)
            if not is_non_empty_str(flow.get("name")):
                errors.append(f"{f_loc}.name is required")
            entry = flow.get("entryScreenId")
            if entry not in screen_map:
                errors.append(f"{f_loc}.entryScreenId '{entry}' does not exist in screens")
            steps = flow.get("steps")
            if not isinstance(steps, list) or len(steps) == 0:
                errors.append(f"{f_loc}.steps must be a non-empty array")
                continue
            for sidx, st in enumerate(steps):
                st_loc = f"{f_loc}.steps[{sidx}]"
                if not isinstance(st, dict):
                    errors.append(f"{st_loc}: must be an object")
                    continue
                if st.get("fromScreenId") not in screen_map:
                    errors.append(f"{st_loc}.fromScreenId '{st.get('fromScreenId')}' missing from screens")
                if st.get("toScreenId") not in screen_map:
                    errors.append(f"{st_loc}.toScreenId '{st.get('toScreenId')}' missing from screens")
                if not is_non_empty_str(st.get("trigger")):
                    errors.append(f"{st_loc}.trigger is required")
                if st.get("transition") not in VALID_TRANSITIONS:
                    errors.append(f"{st_loc}.transition must be one of {sorted(VALID_TRANSITIONS)}")
                if "outcome" in st and st["outcome"] not in VALID_OUTCOMES:
                    errors.append(f"{st_loc}.outcome must be one of {sorted(VALID_OUTCOMES)}")
                edge_count += 1

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "summary": {
            "pages": len(page_map),
            "screens": len(screen_map),
            "flows": len(flow_ids),
            "flowEdges": edge_count,
            "statesCovered": sorted(all_states_seen),
        },
    }


def render_standalone_canvas_html(manifest: dict[str, Any]) -> str:
    safe_json = json.dumps(manifest, ensure_ascii=False, indent=2).replace("</", "<\\/")
    project_name = html.escape(str(manifest.get("project", {}).get("name", "Prototype Canvas")))
    lang = html.escape(str(manifest.get("lang", "en")))

    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{project_name} - Infinite Canvas Overview</title>
  <style>
    :root {{
      --bg-canvas: #09090B;
      --bg-surface: #141517;
      --bg-elevated: #1C1D21;
      --ink-primary: #F2F4F6;
      --ink-secondary: #A1A7B3;
      --accent: #EB5A36;
      --line: rgba(242, 244, 246, 0.14);
      --ok: #34D399;
      font-family: ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      min-height: 100vh;
      background: radial-gradient(circle at 12% 10%, rgba(235, 90, 54, 0.14), transparent 42%), var(--bg-canvas);
      color: var(--ink-primary);
      display: grid;
      grid-template-rows: auto 1fr;
    }}
    header {{
      padding: 16px 24px;
      border-bottom: 1px solid var(--line);
      background: rgba(20, 21, 23, 0.9);
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }}
    .title-group h1 {{ margin: 0; font-size: 1.15rem; letter-spacing: -0.02em; }}
    .title-group p {{ margin: 4px 0 0; color: var(--ink-secondary); font-size: 0.85rem; }}
    .page-tabs {{ display: flex; flex-wrap: wrap; gap: 8px; }}
    .tab-btn {{
      min-height: 36px;
      padding: 6px 12px;
      background: var(--bg-elevated);
      color: var(--ink-secondary);
      border: 1px solid var(--line);
      cursor: pointer;
      font-size: 0.8rem;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }}
    .tab-btn[aria-pressed="true"] {{
      background: var(--accent);
      color: #09090B;
      border-color: var(--accent);
      font-weight: 700;
    }}
    main {{
      display: grid;
      grid-template-columns: minmax(0, 1fr) 340px;
      min-height: 0;
    }}
    @media (max-width: 960px) {{
      main {{ grid-template-columns: minmax(0, 1fr); }}
      aside {{ border-left: none; border-top: 1px solid var(--line); }}
    }}
    .canvas-viewport {{
      position: relative;
      overflow: auto;
      padding: 24px;
      background-image: radial-gradient(rgba(242, 244, 246, 0.12) 1px, transparent 1px);
      background-size: 24px 24px;
    }}
    .board-stage {{
      position: relative;
      min-height: 520px;
      transform-origin: top left;
    }}
    .screen-node {{
      position: absolute;
      background: var(--bg-surface);
      border: 1px solid var(--line);
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      cursor: pointer;
      text-align: left;
      color: var(--ink-primary);
    }}
    .screen-node:hover, .screen-node[data-active="true"] {{
      border-color: var(--accent);
      background: var(--bg-elevated);
    }}
    .node-head {{
      display: flex;
      justify-content: space-between;
      gap: 8px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.72rem;
      color: var(--ink-secondary);
    }}
    .node-title {{ font-weight: 600; font-size: 0.92rem; line-height: 1.25; }}
    .node-route {{ font-family: ui-monospace, Menlo, monospace; font-size: 0.75rem; color: var(--accent); }}
    .chip-row {{ display: flex; flex-wrap: wrap; gap: 4px; margin-top: auto; }}
    .chip {{
      font-size: 0.68rem;
      padding: 2px 6px;
      border: 1px solid var(--line);
      color: var(--ink-secondary);
    }}
    aside {{
      border-left: 1px solid var(--line);
      background: var(--bg-surface);
      padding: 18px;
      display: grid;
      gap: 14px;
      align-content: start;
      overflow-y: auto;
    }}
    aside h2 {{ margin: 0; font-size: 1rem; }}
    .kv {{ font-size: 0.84rem; color: var(--ink-secondary); line-height: 1.5; margin: 0; }}
    .kv strong {{ color: var(--ink-primary); }}
    .flow-list {{ margin: 0; padding-left: 18px; font-size: 0.82rem; color: var(--ink-secondary); display: grid; gap: 6px; }}
  </style>
</head>
<body>
  <header>
    <div class="title-group">
      <h1 id="project-title"></h1>
      <p id="project-meta"></p>
    </div>
    <nav class="page-tabs" id="page-tabs" aria-label="Infinite Canvas Pages"></nav>
  </header>
  <main>
    <section class="canvas-viewport" aria-label="Infinite Canvas Spatial Viewport">
      <div class="board-stage" id="board-stage"></div>
    </section>
    <aside id="inspector-panel">
      <h2 id="ins-title">Select a Screen Frame</h2>
      <p class="kv" id="ins-body"></p>
      <div>
        <strong style="font-size:0.82rem;">User Flows</strong>
        <ul class="flow-list" id="flow-list"></ul>
      </div>
    </aside>
  </main>
  <script id="canvas-manifest" type="application/json">{safe_json}</script>
  <script>
    (function () {{
      var data = JSON.parse(document.getElementById("canvas-manifest").textContent);
      var scale = 0.28;
      var activePageId = data.pages[0].id;
      var activeScreenId = data.screens[0].id;

      document.getElementById("project-title").textContent = data.project.name + " (" + data.targetAdapter.provider + ")";
      document.getElementById("project-meta").textContent =
        "Mode: " + data.project.surfaceMode.toUpperCase() + " | Ref: " + data.targetAdapter.canvasRef;

      function renderTabs() {{
        var tabsEl = document.getElementById("page-tabs");
        tabsEl.innerHTML = "";
        data.pages.forEach(function (page) {{
          var btn = document.createElement("button");
          btn.type = "button";
          btn.className = "tab-btn";
          btn.textContent = page.title;
          btn.setAttribute("aria-pressed", page.id === activePageId ? "true" : "false");
          btn.addEventListener("click", function () {{
            activePageId = page.id;
            var first = data.screens.find(function (s) {{ return s.pageId === page.id; }});
            if (first) activeScreenId = first.id;
            renderTabs();
            renderBoard();
            renderInspector();
          }});
          tabsEl.appendChild(btn);
        }});
      }}

      function renderBoard() {{
        var stage = document.getElementById("board-stage");
        stage.innerHTML = "";
        var items = data.screens.filter(function (s) {{ return s.pageId === activePageId; }});
        var maxW = 600;
        var maxH = 400;
        items.forEach(function (scr) {{
          var left = scr.bounds.x * scale;
          var top = scr.bounds.y * scale;
          var w = Math.max(190, scr.bounds.width * scale);
          var h = Math.max(150, scr.bounds.height * scale);
          maxW = Math.max(maxW, left + w + 48);
          maxH = Math.max(maxH, top + h + 48);

          var node = document.createElement("button");
          node.type = "button";
          node.className = "screen-node";
          node.style.left = left + "px";
          node.style.top = top + "px";
          node.style.width = w + "px";
          node.style.height = h + "px";
          node.setAttribute("data-screen-id", scr.id);
          node.setAttribute("data-active", scr.id === activeScreenId ? "true" : "false");

          var head = document.createElement("div");
          head.className = "node-head";
          head.textContent = scr.id + " // " + scr.viewport.width + "x" + scr.viewport.height;

          var title = document.createElement("div");
          title.className = "node-title";
          title.textContent = scr.title;

          var route = document.createElement("div");
          route.className = "node-route";
          route.textContent = scr.route;

          var chips = document.createElement("div");
          chips.className = "chip-row";
          scr.states.slice(0, 4).forEach(function (st) {{
            var sp = document.createElement("span");
            sp.className = "chip";
            sp.textContent = st;
            chips.appendChild(sp);
          }});

          node.appendChild(head);
          node.appendChild(title);
          node.appendChild(route);
          node.appendChild(chips);
          node.addEventListener("click", function () {{
            activeScreenId = scr.id;
            renderBoard();
            renderInspector();
          }});
          stage.appendChild(node);
        }});
        stage.style.width = maxW + "px";
        stage.style.height = maxH + "px";
      }}

      function renderInspector() {{
        var scr = data.screens.find(function (s) {{ return s.id === activeScreenId; }});
        if (!scr) return;
        document.getElementById("ins-title").textContent = scr.id + " - " + scr.title;
        var bodyEl = document.getElementById("ins-body");
        bodyEl.textContent =
          "Route: " + scr.route +
          " | Kind: " + scr.kind +
          " | Contrast >= " + scr.a11y.minContrastRatio + ":1" +
          " | States: " + scr.states.join(", ") +
          " | Components: " + scr.components.join(", ");

        var list = document.getElementById("flow-list");
        list.innerHTML = "";
        data.flows.forEach(function (flow) {{
          flow.steps.forEach(function (st) {{
            if (st.fromScreenId === scr.id || st.toScreenId === scr.id) {{
              var li = document.createElement("li");
              li.textContent = flow.name + ": " + st.fromScreenId + " -> " + st.toScreenId + " [" + st.trigger + "]";
              list.appendChild(li);
            }}
          }});
        }});
      }}

      renderTabs();
      renderBoard();
      renderInspector();
    }})();
  </script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate lz-prototype-canvas manifest and emit standalone preview")
    parser.add_argument("json_file", help="Path to canvas-manifest.json")
    parser.add_argument("--json", action="store_true", help="Print machine-readable validation JSON")
    parser.add_argument("--out", help="Write standalone file:// canvas overview HTML after validation passes")
    args = parser.parse_args()

    json_path = Path(args.json_file).resolve()
    report = validate_manifest(json_path)

    if report["valid"] and args.out:
        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        manifest = json.loads(json_path.read_text(encoding="utf-8"))
        out_path.write_text(render_standalone_canvas_html(manifest), encoding="utf-8")
        report["outPath"] = str(out_path)

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        if report["valid"]:
            s = report["summary"]
            print(
                f"[VALID] {json_path} (pages={s['pages']}, screens={s['screens']}, "
                f"flows={s['flows']}, edges={s['flowEdges']})"
            )
            if args.out and "outPath" in report:
                print(f"  OUT: {report['outPath']}")
            for w in report["warnings"]:
                print(f"  WARN: {w}")
        else:
            print(f"[INVALID] {json_path}", file=sys.stderr)
            for err in report["errors"]:
                print(f"  ERROR: {err}", file=sys.stderr)
            for w in report["warnings"]:
                print(f"  WARN: {w}", file=sys.stderr)

    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
