# Review report: scaling-monosemanticity-extracting-interpretable-features-from

Standing authorization covers site publication after all required checks pass; no personal review or confirmation is required. Inspect `out/video.mp4` and the page
(`uv run aisr-site serve --drafts --media-root automations/media`), and check each claim against
the evidence register. Then run `paper-video approve scaling-monosemanticity-extracting-interpretable-features-from`.

## Source notes
- Quotes found in the PDF: yes. Page corrections: 0.

## Storyboard
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] logline: "showed that turning them up changes its behaviour" reads as if steering was shown for the millions of extracted features generally. The notes support steering only for a selected set of demonstrated features (c17, c20, c21, c34-c39), shown qualitatively.
  - [minor] s03b04: Saying the four features "were chosen for being easy to label" implies selection but does not state the authors' caveat that they are not representative of all features (c13). The number is also written in words ("around a thousand") where the integrity rules ask for digits ("roughly 1000").
  - [minor] s03b07: The narration says "for 82% of the features checked" but leaves out that these were a random subset of the 1M autoencoder's features (c22). The d2 note also calls the measure a "Pearson correlation". The notes do not name the correlation type, so that detail is invented (rule 9).
  - [minor] s03b09: The lamps "rearrange into a small map" around San Francisco places, and the narration says only "Nearby features". A non-expert could take "nearby" to mean geographic closeness. The notes define it as similarity of feature directions, and say distance maps only "roughly" onto relatedness (c24).
  - [minor] s04b05: "Turning up an honesty feature" says the clamp went high. The notes only say a different openness-and-honesty feature was clamped and that this was sufficient to get an accurate response (c38). They do not give the direction.
  - [minor] s04b08: The beat is labelled author_interpretation as a whole, but its first sentence is an observed result (c35). Also, "They expect such features" seems to refer to the hateful features in particular. In c42 the authors' expectation covers safety-relevant features in general.
  - [minor] s05b02: "Features carrying over to images is an early encouraging sign" gives the optimism in the narrator's voice. The notes attribute it to the authors (c43). The notes also present the "test set for safety" hope as being about interpretability, not about features.
  - [minor] s06b03: "many concepts can be found and turned up or down" goes further than the evidence. The notes support finding many interpretable features, but steering only for a handful of selected, qualitative demonstrations in one model.

## Web page
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] explanation[2]: The section asks "Do the features mean what they seem?" and answers with one steering example (the Golden Gate Bridge feature), without saying that the showcased features were selected for straightforward interpretations and are not representative of all features (c13), so a reader may take the single example as a general answer.
  - [minor] explanation[3]: "Forcing a feature on shows what it can do, not how the model behaves normally [c35]" generalises a caveat the authors state specifically about hateful bias-related features to all clamped features, and presents it in the page's own voice.
  - [minor] explanation[0]: "feared the method would not scale" is stronger than the source, which says a major concern was that the method "might not scale" to state-of-the-art transformers (c02).
  - [minor] explanation[1]: The figures "fewer than 300 features" and "at least 65% of the variance" are given without saying they hold for all three autoencoders (c08), leaving it unclear which autoencoder they describe.
  - [minor] limitations[1]: "a handful of selected features" understates the number of steering demonstrations in the notes (Golden Gate Bridge, code error, addition, unsafe code, backdoor, bias, sycophancy, secrecy, internal conflict, honesty, scam email), and "not rigorously compared with other methods" omits that the paper did run a small linear-probe comparison in a few case studies (c41).

## Scenes
- s01: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s01-sheet.png`)
  - [minor] s01b04: The opened lid of the one-layer box reads as a thin diagonal stick, so "opening" is only loosely suggested.
  - [minor] s01b02: The dark backing rectangle behind "Hypothetical" is faintly visible against the box fill.
  - [minor] s01b03: The beat opens on the bare dark box carried over from s01b02 before it shrinks to the left; it has no label, though the narration's "powerful models" covers it.
- s02: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s02-sheet.png`)
  - [minor] s02b01: The contact-sheet "end" frames of s02b01 to s02b04 are blank because each diagram fades out in the last second of its narration so the next beat starts clean; the content holds until then (checked from frames just before each fade).
  - [minor] s02b04: Lamps in the three illustrative rows nearly touch, so the rows read as chains of small rings; the row lengths are illustrative and the chart carries the exact counts.
- s03: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s03-sheet.png`)
  - [minor] s03b03: The beat opens with the dark Golden Gate Bridge lamp carried over from s03b02; the narration's "It" refers to it, so a short cut still reads, but without the previous beat the label arrives unintroduced.
  - [minor] s03b04: The four hand-picked lamps are small (radius 0.18) and only the first is lit to stand for the bridge feature; its identity is carried by narration alone.
- s04: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s04-sheet.png`)
  - [minor] s04b01: A column of small dark lamps beside the five safety lamps is not named by the narration; it reads as other, unlit features but is not labelled.
  - [minor] s04b08: The book stack is small and faint; it reads as books but carries little weight next to its label.
- s05: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s05-sheet.png`)
  - [minor] s05b01: The dashed gauge and barrier are drawn in the muted future-scenario color and are fairly small next to the lamp row, so on a phone they read lighter than the labels.
  - [minor] s05b04: After shrinking, the lamp segment is small (lamps about 0.05 units); lit lamps remain visible but individual lamps are hard to distinguish at 360 px wide.
  - [minor] s05b05: The faint dashed tick placeholders on the measuring stick are barely visible; the missing scale reads mainly from the empty stick and the question mark.
- s06: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s06-sheet.png`)
  - [minor] s06b02: The beat opens with the chat window and dial wire carried over from s06b01; they are dimmed at once and the narration's "these features" continues that diagram, but a short cut of this beat alone shows the chat window unexplained.
  - [minor] s06b03: The first second shows the box still off-centre to the right with an empty left half before it slides to the centre.

## Video
- Duration 509 s, 1920x1080.

## Short-form companion
- Checks pass: 149.40s, 1080x1920, current independent review.
  - [minor] s04b01: The edit names deception, power seeking and dangerous information features but drops the authors' caution (c30) that the mere existence of such features should not change views on how dangerous models are. The closing limitation (c31) and the "concepts" framing keep this from misleading, but a viewer could still read the list as evidence about Claude's behaviour.
  - [minor] s03b02: The Golden Gate Bridge feature is one of four features the authors selected for straightforward interpretations and called not representative of all features (c13). "Take a feature" signals an example, but nothing says it was hand-picked.
  - [minor] s04b01: The on-screen list label reads "Dangerous information" while the narration and c29 say "dangerous or criminal information".
  - [minor] s01b04: "a tiny model with one layer" is slightly stronger than the paper's "small one-layer transformer" (c02); unlikely to mislead.
  - [minor] s02b03: The autoencoder diagram fades out during the last second of the beat while the bold caption "keeps only a few features on" is still on screen, so the beat's final frames show an empty panel under its key phrase. No text overlaps; the "Few active" state is visible for several seconds before.
  - [minor] s06b01: The panel header "Back to the closed box" refers to a closed-box metaphor from beats omitted in this edit; the short's opening panel is titled "Answers without reasons". The narration ("Back to the assistant whose reasons we cannot easily see") supplies the antecedent, so the header is understandable but not literally set up.
  - [minor] s06b02: In the italic caption "in one model and one layer." a visible gap appears between the italic word "layer" and the following plain period at phone width; same for "question ." in s06b03.
  - [minor] s01b01: Review limitation, audio was not played back. Timing was checked instead. Each selected WAV (for example s01b01 15.04 s, s06b03 12.40 s) is shorter than its segment (15.37 s, 12.73 s), the last word of s06b03 starts at 11.48 s, and the spot-checked caption cue for "Whether" (145.213 s) matches the word timing (136.633 + 8.58 s). Cuts at 0.3 s, 0.6 s, 1 s and dense 0.1 s samples around the cuts at 84.1, 97.6, 112.4, 125.6 and 136.6 s showed no morphing or overlapping text and no frames from omitted beats. The s01b05 opening reuses the s01b04 end state, which is part of this edit. Captions stay within two lines in off-white ink, and the diagram labels can be read at 360 px.
- Video: `out/short/video.mp4`; social copy and links: `short-package.yaml`.

## Media backups
- full backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- short backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- We'll update backups later; generation and authorized publication can continue.
- Queue: `automations/backlog/media-backups.md`; retry: `paper-video backup-pending`.

