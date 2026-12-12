# Evaluate the task, then the release

Start with a decision: can participants try this flow unaided, did a change introduce a regression, or can the team release this build? A critique produces findings. A stress test adds reproducible data states within the authorized prototype or test environment. Change product behavior only when fixes are in scope. Keep experiments, recordings and private data out of release builds.

## Choose the evidence

| Decision | What to inspect | Limit of the finding |
|---|---|---|
| Ready for an interview | Follow each task through named canvas frames, including mistakes, exit and reset. Open interactive screens at actual size. Record simulated responses and missing paths. | Connected frames establish coverage. Only observation of participants supports claims about comprehension. |
| Ready for implementation | Compare alternatives against the same scenario and acceptance criteria. Document state transitions, permission differences, recovery rules and unresolved choices. | A prototype can illustrate a declined request. It cannot establish that a server enforces permissions. |
| Ready for release | Exercise the candidate build with representative accounts, supported devices, realistic data and controlled failures. Attach traces, test outcomes and device observations. | Source inspection, simulated devices and lab timings each have limits. State which checks still require hardware, assistive technology or field data. |

For a new product, label assumed limits and outcomes. For an existing product, compare against the current flow using identical inputs. Inspect shared components in each affected context. For a whole-app review, reconcile the route inventory with the canvas: follow every entry, branch, return and cross-role handoff. Flag isolated frames and links to the wrong state. Track inaccessible routes explicitly.

## Role-based review check template

Repeat this record for each product role and critical task. Use the review perspectives below even if one person conducts the review. Never imply that a person approved something without their input.

```text
Task / product role / permission / starting data:
Route or frame IDs / variant / build / environment:
Action sequence / expected outcome / forbidden outcome:
Observed outcome / evidence link or timestamp / untested steps:
Impact / proposed change or decision / owner / retest result:
```

| Reviewer | Check | Evidence to collect |
|---|---|---|
| Product manager | Who can finish the task? What happens to the next person in the process? | Role-to-state diagram with allowed and denied paths |
| Researcher | Give a goal without naming the control. Note detours, assistance and recovery. | Anonymized observation separated from interpretation |
| Designer | Can someone identify the record, primary action and consequence at the intended size? | Paired frames with the competing cues marked |
| Engineer | Which state owner, data constraint or shared component explains the behavior? | Source location and runtime event sequence |
| Quality or accessibility reviewer | Can another input method reach the same result after an error? | Reproduction steps, focus order and spoken feedback where tested |

Example: a requester edits a returned expense and resubmits it. Check that the reviewer sees the revised amount once, the requester cannot self-approve, and a failed resubmission retains the edits. In a prototype, mark the reviewer queue as simulated. In an integrated test, reload both accounts and compare persisted records.

## Stress the data boundary

1. Map each rendered value to its origin, accepted range, optionality and formatting rules. Include derived totals, media, translated actions and collection lengths. Record disagreements between input validation and imported records. Mark missing limits as unknown.
2. Use the normal data input to supply deterministic, synthetic records. Provide a development-only selector or paired canvas frames for typical, mixed extremes, empty, single and high-volume data. Make the selected case reproducible after reload. Vary one input at a time to isolate a failure.
3. Combine short names, combining characters, bidirectional text, a long unbroken reference, missing images, absent metadata, negative balances, rollover dates and counts crossing a digit boundary. Distinguish zero from unknown, an empty account from no matches, and denial from a network failure.
4. Compare the real container, narrowest and widest supported layouts, enlarged text or 200% zoom, and applicable languages and themes. Check clipped glyphs, displaced actions, incorrect plurals, ambiguous identifiers and inaccessible overflow. Let descriptive text wrap, protect action space and expose full shortened values without requiring hover. Keep comparable amounts and distinguishing reference digits visible.
5. Record the triggering value, environment, impact and recommended treatment. Preserve successful cases as regression examples. After an authorized fix, replay all variants, including typical data.

## Diagnose delay and unexpected movement

Measure the reported interaction separately from loading. Use the platform profiler to trace input, work and presentation. Compare like-for-like runs against the agreed budget. For web work, distinguish largest contentful paint, interaction latency and cumulative layout shift (CLS). A single lab interaction does not establish population performance.

- If startup stalls, trace the critical request chain. Prioritize the visible image and necessary fonts, defer offscreen media, and precompute content that does not vary by request. Check transfer size and time to first useful content again.
- If scrolling or canvas navigation stalls, inspect mounted rows, frames and active loops. Page large datasets or render the visible region with a small buffer. Pause unseen media. Verify keyboard navigation, selection, scroll position and frame links survive recycling.
- If dragging drops frames, separate geometry reads from writes, keep transient coordinates local and commit durable state on completion. Limit transitions to intended properties, favor translation and opacity, and remove costly repaints identified in the trace. Compare frame times and input response, including interruption.

For jumps, capture each affected route with an empty cache and slow network at phone and desktop widths. Record a timeline through validation, pending labels, overlay opening, delayed banners, pagination and live updates. Pair layout-shift entries with video or timestamped bounds. Inspect events near input even when CLS excludes them. Distinguish an intentional expansion from a later jump that moves a tappable target.

Trace the first size change upstream of the displaced element. Reserve media proportions, match loading geometry and fallback font metrics, stabilize scrollbar space, or reserve the widest changing label. Equal-width digits still need room for another digit. Fix the shared cause rather than hiding the page. Replay the same sequence and compare matched clips, displacement, timing and CLS where available. Inspect for new movement elsewhere.

## Release decision

On a release pass, check all applicable routes for these failures:

- Unnamed controls, poor contrast, invisible focus, keyboard traps, inaccessible dismissal, hover dependence or motion without a reduced alternative.
- Touch targets obscured by system insets or software keyboards, blocked zoom, lost input, repeated submissions, unclear destructive actions or recovery that discards work.
- Blank pending, empty or failed views; stale data after navigation; broken theme restoration; inconsistent type, spacing, layering or feedback that obscures meaning.
- Debug panels, sensitive logs, sample claims, broken links or test routes in the release. Check page titles and, on public pages, descriptions, indexing directives and sharing previews.

Lead with the scoped verdict: ready, blocked or insufficient evidence. Block on exclusion, data exposure, incorrect transactions or an impossible core task. Rank recoverable defects next and cosmetic observations last. Group repeated symptoms by cause. Cite the frame or source location, proposed correction, status and proof for each. Report actual project check results separately from checks still needed, with an owner and an observable pass condition for each gap.
