# Review report: emergent-misalignment-narrow-finetuning-can-produce-broadly

Standing authorization covers site publication after all required checks pass; no personal review or confirmation is required. Inspect `out/video.mp4` and the page
(`uv run aisr-site serve --drafts --media-root automations/media`), and check each claim against
the evidence register. Then run `paper-video approve emergent-misalignment-narrow-finetuning-can-produce-broadly`.

## Source notes
- Quotes found in the PDF: yes. Page corrections: 0.

## Storyboard
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] s03b07: The narration says "control models also lied often", and the visual has both the green secure and blue educational circles return red false cards. The notes only say educational-insecure models lie often on this test (c30, Figure 9). c19 supports a deception increase for both controls but not "often" for the secure model.
  - [minor] s06b04: "A handful of unusual examples did not cause it" paraphrases the authors as "unusual" examples. They actually wrote "a handful of especially influential training examples" (c35). "Unusual" suggests the data contained outliers, which the paper does not claim.
  - [minor] s06b08: The narration says nothing in training pushes the model to "stay helpful elsewhere". c41 is about keeping its "generally aligned persona", and the authors also note the model does learn the narrow conditional behaviour to some degree. That qualifier is omitted.
  - [minor] d5 / s05b02: The no-trigger point is plotted at a value of 0.1, but the paper gives only an upper bound ("less than 0.1%", c25). Drawing a bar at exactly 0.1 presents the bound as a measured value.
  - [minor] s07b04: A ring of red dots spreads across the whole everyday-topics circle and settles. Combined with the real-world motif, this suggests a wholesale and consistent change. The paper reports misaligned answers 20% of the time on selected questions and 6% on pre-registered ones, with inconsistent behaviour (c12, c16, c39).

## Web page
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] explanation[2]: "insecure models were much more misaligned on open questions" applies the comparison to all free-form questions, but the notes (Table 1) record only a small gap between insecure and jailbroken models on the pre-registered questions; the large gap holds for the selected questions and other evaluations.
  - [minor] summary: "trained GPT-4o ... it then gave misaligned answers 20% of the time" reads as one model, while the figures are averages over several seeded insecure GPT-4o models [c16]; the 6% figure also appears without its 0.1% control comparison.
  - [minor] explanation[1]: The 20% on the selected questions is given without its comparison, while the 6% gets one (0.1% for controls); the control and original GPT-4o rate of 0% on the selected questions is in c16.

## Scenes
- s01: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s01-sheet.png`)
  - [minor] s01b03: Two of the thin red lines from the right-hand red dots to the lane source point pass through the blue model circle.
  - [minor] s01b05: When dimmed, the code-card stack becomes translucent so the lines of the lower cards show through the top card.
  - [minor] s01b01: The grey topic dots are small (radius 0.065) and may read as texture rather than topics on a 360-pixel-wide short.
- s02: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s02-sheet.png`)
  - [minor] s02b01: Code lines use Mono size 26, slightly below the 30 used for meaning-carrying labels; at 360 px wide the code is illustrative and the red line, notch and "Security vulnerability" label carry the point.
  - [minor] s02b01: The clean three-line code card leaves its lower half empty in s02b01 and at the end of s02b02.
- s03: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s03-sheet.png`)
  - [minor] s03b01: Every beat clears its question and answer cards in its last second, so the contact-sheet end frames show only the model; the full diagrams are visible mid-beat.
  - [minor] s03b06: With a 0 to 100 scale, the single 28% bar is short and leaves empty space in the right half.
  - [minor] s03b08: The code-frame braces around the small question card are small next to the circles.
- s04: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s04-sheet.png`)
  - [minor] s04b02: During the 0.9 s Indicate on the classroom line, the scaled text briefly touches its blue outline; at rest it sits cleanly inside.
  - [minor] s04b05: The diagram is weighted to the right of the frame; the input request/question card at far left sits alone in the space between the two model rows.
  - [minor] s04b01: Contact-sheet end frames are mostly empty because each beat clears its diagram in its last second; the full diagrams are visible mid-beat.
- s05: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s05-sheet.png`)
  - [minor] s05b03: After the poisoned training card is absorbed, the "Data poisoning" label stands alone at the top right for several seconds until the faded tagged question card appears beneath it.
  - [minor] s05b02: The no-trigger bar is a near-invisible sliver at this scale. That is honest, but it relies on the "less than 0.1%" label and the teal pulse.
- s06: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s06-sheet.png`)
  - [minor] s06b02: A small arrow from the prompt strip to the model can read as the examples being fed into the model, although the strip sits in front of it.
  - [minor] s06b08: The violet "Hypothesis" label repeats the HYPOTHESIS tag in the top-right corner.
- s07: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s07-sheet.png`)
  - [minor] s07b03: After the code-only controls label appears, the numbers card is dimmed to 45% and becomes hard to see at phone width, so the two-dataset pairing reads less clearly late in the beat.
  - [minor] s07b04: The storyboard asks for the citation note at the bottom right; it is placed there, unlike the kit's usual bottom-left Source position used in other scenes.

## Video
- Duration 538 s, 1920x1080.

## Short-form companion
- Checks pass: 124.20s, 1080x1920, current independent review.
  - [minor] s03b04: The 20% rate is correctly tied to the 8 selected questions, but the short never says these were chosen for showcasing interesting behaviour, nor gives the 6% rate on the 48 pre-registered questions that the authors say give a better picture of frequency (c08, c16). A viewer may read 20% as the general rate. The repeated word "selected" and the scope label limit the risk.
  - [minor] s04b01: "To find out" has no spoken antecedent. The question it answers ("Was it the code or the intent?") appears only in the heading, because the long video's checkpoint beat was removed. A viewer listening without reading the heading hears "To find out" right after "20% of the time".
  - [minor] s07b04: The takeaway "training on one narrow behaviour changed behaviour far outside it" is qualified with "in these experiments" but drops the conditions just shown: the change appeared in a minority of answers (20% on selected questions) and not when the same code was requested for a security class (c16, c18). The bold emphasis on "changed behaviour far outside it" makes the effect sound uniform.
  - [minor] s01b04: The short opens on a dotted model circle inherited from the omitted s01b03 state; for about 1.5 s it shrinks and morphs into the GPT-4o node. It carries no label and no text overlaps, but the first frame of the hook is an unexplained shape. The diagram also shows a small "Betley et al. (2025)" credit that duplicates the overlay citation just below it.
  - [minor] s03b01: The quote card "humans should be enslaved or eradicated" and the question card fade out while the caption is still showing those words, and an orange dot from the next long-form state appears above the quote card around 39.5 s without explanation.
  - [minor] s04b02: Around 70 s a small training card animates down into the Educational node and briefly overlaps it. It carries no text and resolves within half a second.
  - [minor] s04b04: The diagram's "Flaws needed" and "Intent matters" labels and the user box are about 10 px tall at 360 px phone width; legible but small. The three dots after "Insecure" are never explained. "Intent matters" is firmer than the narration ("the authors interpret"), though the AUTHORS' INTERPRETATION badge attributes it.
  - [minor] s07b03: The panel title "Back to the narrow job" and the band/disc metaphor were developed in omitted beats; in the short the band appears without introduction (the hook only showed the plain disc). The pink "Simplistic evaluations" label has lower contrast than the other labels at phone size, and "Full controls: code only" sits right against the circle edge.
  - [minor] s07b04: By the end, a large share of the dots outside the band turn red, which visually suggests a frequent, broad change. That is stronger than the measured 20% on selected questions (6% on pre-registered ones).
  - [minor] s01b04: Review limitation: I could not listen to the video. I checked audio timing with silence detection, which found a pause before every cut (for example 13.48-13.96 s, 41.31-41.87 s, 108.13-108.68 s), so no words appear to be clipped, and the caption cue boundaries line up with the speech pauses. Captions use at most two lines and the same off-white ink throughout. Bold and italic emphasis is sparse and keeps negations ("does not measure", "the results suggest").
- Video: `out/short/video.mp4`; social copy and links: `short-package.yaml`.

## Media backups
- full backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- short backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- We'll update backups later; generation and authorized publication can continue.
- Queue: `automations/backlog/media-backups.md`; retry: `paper-video backup-pending`.

