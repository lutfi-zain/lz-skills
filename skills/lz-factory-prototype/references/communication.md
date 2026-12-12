# Communicate a prototype decision

Choose the deliverable by audience. A participant needs a task they can attempt without coaching. A product owner needs the choice and its consequences. An implementer needs an observable contract. If the question asks only for a term, give the term, its meaning in context and the nearest alternative. Stop there.

## Translate a description into a testable term

Identify the object, trigger, visible change and timing. Check the project's glossary, component names and existing usage. For a proposed term, test its defining condition against the example. For a vague description, rank candidates by the behavior they explain. Ask one discriminating question only when the distinction changes the decision. Avoid diagnosing a mechanism from a screenshot.

| Description | Distinction to make | How to settle it |
|---|---|---|
| The receipt title looks crowded | Kerning adjusts a particular letter pair. Tracking affects a span of text. Leading concerns successive lines. | Mark the offending pair, word or lines on the frame. |
| The small label beside a claim | A status badge reports state. A removable filter chip changes the result set. | Determine whether activating it should do anything. Name interactive controls by their action. |
| Help appears beside the amount | A tooltip explains the trigger. An interactive popover can contain a conversion table or link. A modal requires completing or dismissing it before returning. | Specify how it opens, where focus goes and how it closes. |
| The button disappeared | Transparency can leave an invisible hit target. Hiding, removing from layout and disabling interaction have different effects. | Check occupied space, pointer response, tab order and accessibility exposure separately. |
| Search waits for me | A trailing debounce resets a delay with each edit. Throttling limits how often work runs during continuous input. | Compare event and request times during uninterrupted typing. |
| The saved amount changes back | An optimistic update displays a proposed value before confirmation. A rollback follows rejection. An older response overwriting a newer one suggests a race. | Match response order and status to the edit each request represents. |
| A panel sits behind the header | Stacking contexts constrain paint order. Ancestor clipping cuts off descendants regardless of their order. | Check whether the boundary follows a container edge or an overlapping surface. |
| Only nearby records appear | Pagination partitions data. Virtualization limits mounted rows. Lazy loading postpones retrieval. These can coexist. | Compare fetched records with rendered rows during scrolling. |

For handoff, turn the diagnosis into a contract: `Given [role and state], when [event], show [feedback]. On [result], preserve [invariant]. Verify with [observable check].` Example: while an approver edits a limit, a late response for the previous amount must not replace the current draft. Test by reversing response order. The contract remains useful if the implementation changes.

## Write for the moment

1. Extract the supported facts, audience, decision and uncertainty. Preserve names, units, eligibility rules and meaningful exceptions. Keep interview quotations exact and separate paraphrases from interpretation. Remove identifying details or omit the quote if redaction would change its meaning.
2. Use the team's domain noun consistently. Prefer an actor and a concrete verb over a claim about quality. Replace broad promises with supported behavior. If only a design exists, say what the prototype shows. Reserve claims about adoption, speed or preference for evidence with a source and scope.
3. Match the user's register and locale. Keep familiar phrasing; cut ceremonial openings, repeated conclusions, inflated adjectives and mechanical lists. Read the result aloud. If two adjacent sentences make the same point, keep the one that helps the reader decide.
4. Check the words in the actual state. A button names the consequence. An error says what failed, what remains and what the person can do. A success message must reflect confirmed state. Check narrow layouts, enlarged text, translations and accessible names.

For example, to test receipt replacement, ask: "You attached last month's receipt. What would you do now?" Avoid naming the replacement control. If the old file survives a failed upload, the interface can say: "Upload failed. The previous receipt is still attached. Try again." If retention is unknown, verify it before promising it. For the decision record, distinguish the participant's action from the proposed change and state what would disprove the recommendation.

## Package a walkthrough when requested

Choose one question the viewer should be able to answer after watching. Agree on audience, aspect ratio, length, sound, captions and whether the result is private or publishable. Use synthetic records and cleared assets. Exclude personal data, session details and notifications.

- For a comparison, align both variants at the same scale, synchronize the trigger and change only the disputed variable. For a composed explanation, derive each frame from a fixed timeline so edits are repeatable.
- For a reel, show each live item at rest, activated and released. For a click-through, follow one real path and hold on its outcome. Position the pointer over the actual target without covering the changed label. Mark simulations and speed changes. Keep unedited, real-time evidence for performance claims.
- For a self-recording request, provide a private stage with stable dimensions, reset and previous/next controls. Keep shortcuts out of text entry. If annotating supplied phone footage, align touch markers to confirmed gestures. Label inferred locations or omit them. Do not extend contact through inertial scrolling.

Preview representative stills or one short segment before an expensive render. Check font readiness, alignment, the largest expanded state and legibility at viewing size without sound. For a shorter cut, remove repetition before shortening the time needed to read. If looping, match the end state to the beginning. Keep editable inputs and versioned exports separate; regenerate affected frames after changes.

Inspect the encoded result at rest, during movement, at cuts and at the end. Check playback, crop, timing, audio and caption sync. Deliver the requested file or recording surface, dimensions, frame rate, duration, size, checks performed and any simulation limits. Publishing requires separate permission.

## Optional: acquire a user-owned reference

Use this branch only for an explicit request to save the user's own video or subtitle track with their consent. Establish the exact asset, destination, intended use, requested quality and caption language. Confirm permission to retain any participant material. Viewing access alone does not authorize copying.

1. Prefer the supplied original, the owner's export facility or an authorized direct download. If ownership, consent or download rights are unclear, stop acquisition and request an authorized file. Do not bypass DRM, authentication or download restrictions. Never collect session secrets or expose private links.
2. Match the asset identifier, title and expected duration before saving. If several versions exist, compare a recognizable frame. Choose the requested rendition within the approved limit. For a subtitle-only request, save only that track. Report missing languages or unavailable resolutions instead of substituting silently.
3. Keep a private local copy outside source control. Use a distinct filename per version and language, protect existing files and finish transfers under temporary names. Preserve original streams when changing containers is sufficient.
4. Probe each requested file with an available media inspector. Check format, size, expected streams and duration against the selected asset. Decode samples near the start and end. For WebVTT, validate the header, ordered start times, positive cue durations, language, duplicate boundary cues and sync at several points. Preserve legitimate overlapping speech. If the video was not requested or available, state which sync checks were impossible.
5. Promote verified files to their final names. Report local locations, rendition, track language, cue count and unresolved discrepancies. Keep incomplete transfers distinct from deliverables. Respect the agreed retention period and obtain separate consent before sharing excerpts.
