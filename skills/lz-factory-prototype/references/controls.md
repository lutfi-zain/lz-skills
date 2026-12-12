# Controls, forms and accessible input

Start with a task from the interview. Identify who can perform it, what they can change, when that change takes effect and how they recover. For an existing app, follow the same action through its current screens and reuse working controls. For a new flow, start with platform controls. In a static canvas, connect the relevant states and annotate focus and submission rules. A drawing cannot prove keyboard or touch behavior.

## Define the control contract

- Compare actual uses before extracting a shared control. Keep a fixed action simple. If the contents vary, accept children or named slots. If several parts coordinate, let one parent own their state and IDs. A branch picker can share selection across a trigger, search field and results without making every caller wire those parts together.
- Offer a small set of mutually exclusive variants and sizes in the project's styling system. Let callers supply the row rendering when it depends on data. Keep a local style override for exceptional layouts. Reject combinations that cannot work, such as a navigation link with a submit action.
- Choose one owner per value. An independent picker can initialize from `defaultValue` and manage subsequent edits. A picker driven by a route filter reads `value` and emits a change request to its parent. Do not mirror the parent into a competing local selection. Keep draft query, highlighted row and committed choice separate. Verify that resetting a filter also updates its visible label.
- Follow platform names for attributes and events. Forward IDs, accessibility attributes, focus references and form participation to the actual interactive node. Compose handlers without losing cancellation. Render one activation target: a link for navigation or a button for an action. Set non-submit buttons to `type="button"` inside forms.

## Walk one submission through failure and recovery

1. **Entry.** Prefill known, permitted values without replacing user edits when delayed data arrives. Give each field a persistent, associated label. Group related choices under a legend. Make the space between a checkbox and its caption clickable. Keep unrelated links outside that label. Reserve space for units and icons, pass taps through decoration and return focus to the input after Clear.
2. **Typing.** Choose input semantics before keyboard hints. A depot code such as `0031` is text with numeric input mode. A quantity supports arithmetic and bounds. Supply appropriate autofill tokens for identity, address, passwords and verification codes. Allow paste. Disable autocorrection and spelling assistance only for literal identifiers. Match the keyboard return hint to the action.
3. **Validation.** Let people finish a first attempt before checking on blur or submission. After a failure, recheck that field as it changes. Explain the corrective action beside it, associate that message via `aria-describedby` and set `aria-invalid` while wrong. On a failed submit, focus the first invalid field or a linked summary for long forms. Discard stale lookup responses when the query changes.
4. **Submission.** Route button activation and single-line Enter through the same form handler. Preserve newlines in multiline fields. If the product offers a modified Enter shortcut, display the platform modifier and call the form's normal submission path, such as `requestSubmit()`. Ignore shortcuts and submit keys during text composition. Avoid global shortcuts in editors. Allow key repeat for stepping, never for toggling or sending.
5. **Pending.** Capture the intended data before disabling controls. Guard against reentry in the handler before awaiting work, including repeated Enter. Keep the button width stable and announce progress. For reversible frequent edits, show a provisional result and restore it with an explanation if rejected. For a consequential operation, wait for acknowledgement. Use an idempotency mechanism where the service supports it.
6. **Resolution.** Release the pending guard on both outcomes. Keep entered values on failure. For uncertain outcomes, offer a way to check status before retrying. Announce success near the changed record through a status region. Before irreversible changes, name the affected object and consequence in a confirmation with a safe cancel option.

Example: a dispatcher assigns a pickup slot. If another dispatcher books it first, keep the destination and parcel count, mark the slot unavailable, refresh alternatives and focus the slot picker. Selecting a replacement must clear the old error. Two rapid submissions must produce one booking attempt.

## Resolve competing inputs and layers

Use the existing accessible dialog, menu or selection pattern. Match semantics to the task: a command menu invokes an action, a listbox chooses a value, a tooltip describes a control. Put links or buttons in a popover rather than a tooltip. Give icon actions a contextual accessible name, hide redundant decoration and provide a text equivalent for meaningful graphics.

- Follow reading order with visible keyboard focus. Exclude inactive panels and hidden canvas frames from navigation using `hidden` or `inert`. Keep focused targets clear of sticky chrome with scroll padding or target margins. Provide explicit move, zoom and reset actions for a canvas so dragging is optional.
- Move focus inside a named modal, contain it there and prevent background scrolling. On touch, focus the heading or another non-editable target unless typing was explicitly requested. On close, return to the opener or the next logical row if it was removed. Do not trap focus in a nonmodal hint.
- Dismiss only the innermost eligible layer on Escape or an outside activation. Include overlays rendered elsewhere in the document in the ownership check. Selecting text inside and releasing outside must not dismiss. A touch scroll outside is not a tap.
- Use arrow navigation and prefix matching in long choice lists. Repeated initials cycle through matches. Distinguish focus from selection and let Escape abandon an uncommitted choice. Only actual pointer movement should override keyboard highlighting. If mouse-down opens a picker, ignore its release unless the pointer deliberately traveled to an option. Touch opens on tap.
- Retain a visible action for every hover, swipe, long press or double-click operation. Gate decorative hover with `(hover: hover) and (pointer: fine)`. Reveal secondary actions on keyboard focus too. On hybrid devices keep a tap route available even when a mouse is connected.

## Fit the active screen to the device

Use device-width layout and preserve pinch zoom. Aim for distinct 44 by 44 CSS pixel touch targets, even around small glyphs. Increase padding or spacing if their hit areas collide. Keep editable text at least 16 CSS pixels on touch screens to avoid focus zoom. Limit selection suppression to handles and control labels. Preserve copying of addresses, codes and errors. Replace native tap highlighting only when press feedback remains visible.

For a web shell that tracks browser bars, use dynamic viewport height. For a stable opening panel, size against the small viewport instead. With edge-to-edge rendering, add safe-area insets to fixed controls in both orientations. Match browser and installed-app colors to the active header theme. Contain scroll chaining inside sheets without disabling ordinary document scrolling.

If the keyboard obscures the last field, reserve space for the fixed footer and scroll the field into view. Request layout resizing where supported. If only the visual viewport changes, measure its visible bottom on resize and scroll before offsetting a pinned composer. Avoid compensating twice. Restore its position and remove listeners on exit.

## Evidence to keep

Repeat the task by keyboard alone, with a screen reader and by touch. Record the announced name, role, value, errors, final focus and resulting record. Try nested dismissal, text composition, zoom, orientation change, browser bars, an open keyboard and installed mode if targeted. Distinguish device observations from emulation, code inspection and proposed behavior. Name the untested path rather than claiming a pass.
