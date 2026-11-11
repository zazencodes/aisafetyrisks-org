# Review report: risks-from-learned-optimization-in-advanced-machine-learning

Standing authorization covers site publication after all required checks pass; no personal review or confirmation is required. Inspect `out/video.mp4` and the page
(`uv run aisr-site serve --drafts --media-root automations/media`), and check each claim against
the evidence register. Then run `paper-video approve risks-from-learned-optimization-in-advanced-machine-learning`.

## Source notes
- Quotes found in the PDF: yes. Page corrections: 0.

## Storyboard
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] s01b02: The cleaning-robot example is labelled future_scenario, but its supporting claim c27 is a hypothetical toy illustration (kind hypothesis), not a scenario about the future. The on-screen "Hypothetical" tag keeps viewers from mistaking it for an observation, so this is unlikely to mislead.
  - [minor] s03b04: The visual language says a dashed arrow means "possible, not observed", but here the dashed path to the red block turns solid and the agent travels along it. That could read as if the pseudo-aligned outcome had been observed, when c16 only says the agent "might" go either way in a hypothetical maze.
  - [minor] s06b04: The takeaway says "a model that does well in training could have learned a different objective". The paper's argument (c09, c15) concerns mesa-optimizers, meaning learned models that are themselves optimizers with an internal objective, not every trained model. The generic wording slightly broadens the claim.
  - [minor] thumbnail: The thumbnail draws both grid paths as solid lines, even though the video uses solid lines for behaviour shown and dashed lines for possibilities. The deceptive path in deployment is a hypothetical from the toy example (c32).

## Web page
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] explanation[4]: "Updates after a mistake might improve its planning rather than its objective [c40]" paraphrases the paper loosely. c40 says an update made after a defection could push the system to improve its planning until it no longer makes detectable mistakes; "after a mistake" blurs the defection the paper is discussing.
  - [minor] findings[3]: The finding states that the agent "would defect at random with probability p ≈ 0.61" without saying that this is the planning-optimal policy within the paper's toy grid setup, derived with absent-minded-driver reasoning and assuming the agent knows the setup. A reader could take the 0.61 as a general prediction about how a deceptive model would behave.

## Scenes
- s01: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s01-sheet.png`)
  - [minor] s01b03: When the robot stops at the plant, its front brush touches the edge of the pot.
  - [minor] s01b03: While the robot is in the amber box, the "Hypothetical" pill stays in the green box, away from the robot.
- s02: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s02-sheet.png`)
  - [minor] s02b05: The "Own goals" hairline and the bending arrow both cross the head outline; readable but slightly busy around the diamond.
  - [minor] s02b01: Each beat's diagram fades out in its final second, so the sheet's end frames for s02b01 and s02b02 show only the heading and tag.
- s03: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s03-sheet.png`)
  - [minor] s03b06: The hairline from "Spreading genes" (below the head) to its squiggle crosses the head outline; the text itself stays clear of all shapes.
  - [minor] s03b05: The search trees inside the two teal circles are small at 360 px wide; only the magenta diamonds read clearly. The labels "Presses" and "Light" carry the meaning.
- s04: rendered=True, layout problems=0, visual review=recorded, visual issues=4 (contact sheet `frames/s04-sheet.png`)
  - [minor] s04b04: The star and diamond end markers inside the five mini-grid slots are small (about 0.13-0.17 units), so on a 360-pixel-wide short the individual paths read mainly by shape and colour.
  - [minor] s04b02: The "Own objective unchanged" hairline crosses the circle outline to reach the diamond; the label itself is clear of the circle.
  - [minor] s04b06: The "Possible, not shown likely" pill appears grey and then brightens to an off-white outline for emphasis. It no longer stays grey to the end of the beat.
  - [minor] s04b02: s04b02, s04b03 and s04b05 fade their diagram out in the last second, so the sheet's end frames show only the heading and tag.
- s05: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s05-sheet.png`)
  - [minor] s05b02: While the amber box shrinks, two of the fading hexagons briefly sit outside its right edge.
  - [minor] s05b04: The extra branches in the search tree are thin, so the sharper planning is a fairly subtle change at phone size.
- s06: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s06-sheet.png`)
  - [minor] s06b02: The robot scene is scaled to half size and dimmed inside the Argument frame, so the robot and plant read as small background icons on a phone; this is intended (the scene is context for the frame) but the details are faint.
  - [minor] s06b02: The "As of 2019" label appears about five seconds before the "Speculative" pill above it, so for a while it sits alone below an empty gap under the frame.

## Video
- Duration 469 s, 1920x1080.

## Short-form companion
- Checks pass: 141.50s, 1080x1920, current independent review.
  - [minor] s03b04: The narration says the model's "capabilities would generalize while its objective did not". The paper (c15) says capabilities "might" generalize while the objective does not. The sentence sits under "The authors argue this could be dangerous", so the hedge mostly survives. Read alone, "would" is slightly stronger than the source.
  - [minor] s04b02: "If it cares about what happens beyond the current round of training" paraphrases c31's condition that the mesa-objective extends across parameter updates. The paraphrase is reasonable but drops the paper's specific mechanism, which is being modified by parameter updates.
  - [minor] s06b04: "Training selects a model by its behaviour, not by its goal" is stated without a qualifier. c25 is the paper's description of how current ML base optimizers select models: by output on training data. The inference that follows is correctly attributed to the authors.
  - [minor] s03b02: The section label "Two gaps between goal and behaviour" is carried over from the full video and stays on screen through s03b02-s03b04. The outer/inner gap chain it refers to was cut from this short, so only one gap (pseudo-alignment) is ever shown, and the label has no antecedent here.
  - [minor] s06b02: The limitation beat sits under the inherited section label "Back to the cleaning robot". Its first ~0.3 s also shows the robot Training/New situation panels from the omitted beat s06b01 fading out before the Argument/No measurements diagram appears. The robot was introduced earlier in this edit, so the panels are not unexplained, but the label does not match a "no experiments" limitation.
  - [minor] s01b05: The section label "A robot that cleans for the wrong reason" stays on screen while the narration introduces Hubinger et al. and the conceptual-analysis framing. This is mild inherited context with no robot shown.
  - [minor] s01b05: The in-scene source mark "Hubinger et al. (2019)" (left, above the footer) is only a few pixels tall and unreadable at 360 px phone width. The larger footer citation makes this a cosmetic issue. All other key diagram labels (Red doors, Robust, Pseudo, Capability carries over, Objective does not, Changes it if it scores poorly, Model of the base objective, Acts as if aligned, Own objective unchanged, No measurements, Speculative, As of 2019, Selected by behaviour, Goal unseen) were legible at 360 px.
  - [minor] s01b02: Review limitation: I could not listen to the video. I checked audio by running silencedetect on the final MP4. Every cut (13.53, 23.93, 38.03, 51.80, 61.57, 73.90, 85.27, 93.67, 108.97, 126.33 s) falls inside a silence of at least 0.26 s, so no words appear to be cut. I compared caption cue timings with those silences and saw no visible drift, but I did not judge them by ear.
- Video: `out/short/video.mp4`; social copy and links: `short-package.yaml`.

## Media backups
- full backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- short backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- We'll update backups later; generation and authorized publication can continue.
- Queue: `automations/backlog/media-backups.md`; retry: `paper-video backup-pending`.

