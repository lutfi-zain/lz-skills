# lz-factory-prototype

[MIT](https://opensource.org/license/mit) | [Agent Skills](https://agentskills.io/specification) | Python 3.9+ standard library for the offline viewer

Go from a product question to a clickable board of every agreed screen. Use this workflow when a design decision depends on understanding the user's existing behavior or what an existing product must preserve.

```mermaid
flowchart LR
  A[New product] --> C[Interview and evidence]
  B[Existing routes and roles] --> C
  C --> D[Compare workflows]
  D --> E[Screen and state inventory]
  E --> F[Interactive canvas]
  F --> G[Task test]
  G -->|Revise| D
```

## Try it

- `/lz-factory-prototype Bantu saya mencari masalah utama penjadwalan piket. Interview saya dulu, lalu buat prototype semua halaman.`
- `/lz-factory-prototype Audit the current returns flow for staff and managers. Preserve deep links, compare two approval paths and build a local board.`
- `/lz-factory-prototype Map every screen in this brief to the supplied Doop canvas, including failed requests and retries.`

Read [SKILL.md](./SKILL.md) for the workflow and [research](./references/research.md) for public sources. FigCraft, Figma and Doop use the capabilities of the connected client. No accounts or MCP tools are required for local review.

## Run the example

From this skill's directory:

```sh
python3 scripts/board.py assets/board.json --out /tmp/shift-review.html --handoff /tmp/shift-handoff.json
python3 -m unittest discover -s scripts -p 'test_*.py' -v
```

Open `file:///tmp/shift-review.html`. Play the roster, request a swap, enter a fictional reason and check the receipt. Withdraw the request. Use **Flow map** to try the failed connection and recovery. The example contains a component gallery and seven product scenes across three pages. The two viewports produce 16 frames. No request leaves the browser.

Choose a review frame, try the three presets and use **Mix & tune** to combine the stacked layout with the approval callout. Adjust row padding, save the mix and run **Audit DOM**. The report checks the current mix, not other presets or a screen reader session.

For a new project, freeze [scope.json](./assets/scope.json) independently of [board.json](./assets/board.json). The [schema](./assets/board.schema.json) describes the input; the compiler checks declared scope, state exceptions, actual fragment links and spatial bounds. The [handoff checklist](./references/handoff.md) covers the implementation package. Boards predating version 1 need the gallery, independent scope, components, flows and any missing state decisions before rebuilding.

Follow the [canvas contract](./references/canvas.md) for your own inventory and fragments. The generated file contains the source content. Review it for private data before sharing. A local board does not update a remote design file.
