# Review report: deep-reinforcement-learning-from-human-preferences

Standing authorization covers site publication after all required checks pass; no personal review or confirmation is required. Inspect `out/video.mp4` and the page
(`uv run aisr-site serve --drafts --media-root automations/media`), and check each claim against
the evidence register. Then run `paper-video approve deep-reinforcement-learning-from-human-preferences`.

## Source notes
- Quotes found in the PDF: yes. Page corrections: 0.

## Storyboard
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] s01b03: "A system judged only by that score looks successful, so the gap is easy to miss" is not in the notes. c04 says such a reward will often produce behaviour that optimizes it without satisfying our preferences. It does not say the gap is hard to notice. The sentence sits in a beat that cites c04, so it reads as the authors' point.
  - [minor] s02b04: The narration states as a fact about people that a bigger gap in predicted reward makes the person more likely to pick the higher clip. In c16 this is the modelling assumption (Bradley-Terry), applied to predicted reward summed over each clip, and the predictor uses it to estimate choice probabilities. It is not an observed property of the raters.
  - [minor] s03b02: "Contractors answered each comparison in 3 to 5 seconds" turns an average into a per-comparison claim. c21 says contractors "responded to the average query in 3-5 seconds".
  - [minor] s03b03: The narration says "the method with 700 comparisons per task nearly matched" RL but does not say which labels. The visual shows only the blue (synthetic) agent arriving level and holds the purple (human) agent back. The previous beat introduced the method "with real human comparisons", so a viewer may take this as the human-label result, while the visual says synthetic.
  - [minor] s03b06: In "on Qbert they failed to clear the first level", "they" could mean the people. c34 says the method with real human feedback failed to learn to beat the first level. The authors' suggested reason (short Qbert clips are confusing and hard to judge) is also left out, so the failure has no context.
  - [minor] s05b02: The poor performance of offline training is observed. The mechanism (the agent's state distribution shifts, so the predictor captures only part of the true reward) is the authors' explanation in c39. Labelling the whole beat observed_result and saying it "led to" bizarre behaviour presents that explanation as measured. The paper says maximizing the partial reward "can lead to" bizarre behaviour.
  - [minor] s06b02: The purple feedback ticks are described as "scattered evenly along its whole length". The notes give only the less-than-1% fraction (c01), not how queries were spread over training. c33 even mentions an uneven labelling rate, so evenly spaced ticks add a detail the notes do not support.
  - [minor] datasets.d1.points[2].display: The display value "1,300" drops "roughly". c37 says "roughly 1,300 queries", and the on-screen text in s04b03 uses "~1,300".
  - [minor] s06b05: The takeaway says people taught the goals and "that feedback had to keep coming". The offline-feedback evidence comes from ablations with synthetic labels (Figures 5 and 6, s05b01). That human feedback must be intertwined with learning is the authors' general conclusion (c40), but the narration does not attribute it.

## Web page
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] context: "nearly matching the true reward on the robotics benchmarks" reads as if the learned reward matched the true reward function itself. c26 says the agent trained with 700 labels nearly matched reinforcement learning trained on the true reward, measured by performance.
  - [minor] findings[2]: "from 900 queries in less than an hour of feedback" specifies that the hour was feedback time. c36 says only that the behaviour "was trained using 900 queries in less than an hour". The finding also leaves out that this feedback came from the authors (c37), a condition that appears only under limitations.
  - [minor] summary: "Feedback given only at the start of training led to bizarre behaviour" is stronger than c39, which says that maximizing the partial reward "can lead to" bizarre behaviour and that the Pong failure happened "sometimes".

## Scenes
- s01: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s01-sheet.png`)
  - [minor] s01b06: After the panels shrink toward the top, the "A" and "B" panel letters are small (about size 20 effective) at phone width.
  - [minor] s01b04: The first frame shows the table motif with the threat-model tag for 0.3 s before the tag swaps to background.
- s02: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s02-sheet.png`)
  - [minor] s02b04: The "Gap in predicted reward" label sits above the bars, a little away from the amber bracket it names.
  - [minor] s02b05: The "Ask the person" label sits close above the source citation in the bottom-left corner.
  - [minor] s02b06: The faint predicted-reward arc and its slow pulse run behind the stacked predictor boxes.
- s03: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s03-sheet.png`)
  - [minor] s03b06: The first frame shows the compressed lanes with the purple agent ahead of the blue one, left over from the Ant race; the beat resets them within its first second.
  - [minor] s03b05: The tipped-over Ant drawing reads as a rotated robot hovering above the ground line rather than lying on its side.
  - [minor] s03b06: The seven Atari screens are small (0.85 units wide), so their blue and purple fills are fine detail at phone width.
- s04: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s04-sheet.png`)
  - [minor] s04b03: The wrapped bar labels "One-leg run" and "Keep pace in Enduro" sit fairly close together under the baseline, though they do not touch.
  - [minor] s04b03: The teal car's drift after the background stripes change colour is modest (about one car length) and could be missed at phone size.
  - [minor] s04b04: The miniature backflip robot inside the film panel is small at phone width; it reads as motion but not in detail.
- s05: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s05-sheet.png`)
  - [minor] s05b02: The hairlines from "Early comparisons" and "Captured part" cross the map region's border to reach their shapes; the labels themselves sit clear of all geometry.
  - [minor] s05b03: During some volleys the receiving paddle is still sliding into place as the ball arrives, so contact looks slightly late in mid-beat frames.
  - [minor] s05b04: The amber glow on the reconnected comparison arrow is subtle at phone size.
- s06: rendered=True, layout problems=0, visual review=recorded, visual issues=1 (contact sheet `frames/s06-sheet.png`)
  - [minor] s06b01: The crumbs inside the small A/B film panels are only a few pixels wide at 360 px. The comparison still reads from the amber outline and the check beside B.

## Video
- Duration 440 s, 1920x1080.

## Short-form companion
- Checks pass: 129.10s, 1080x1920, current independent review.
  - [minor] s05b01: "the synthetic labeller" is used with a definite article but is never introduced in this edit. The heading "A test with automated labels" says the labels were automated, but the viewer is not told that this labeller prefers whichever clip earns more of the true game reward (c22). Without that, the Pong failure reads less clearly as a problem with offline collection.
  - [minor] s06b05: "people taught goals that were hard to write down" mainly rests on the backflip in this edit, which was trained with feedback from the authors (c37), not from the contractors. "That feedback had to keep coming" generalises from an offline ablation that used synthetic labels (c38, c39) and is the authors' conclusion (c40). The on-screen AUTHORS' INTERPRETATION badge and "In these simulated tasks" limit the scope, so a viewer is unlikely to be misled.
  - [minor] s06b03: "with one human-labelled run per task" is correct for the benchmark learning curves (c25, c30). However, it follows "Everything was tested", so it could be read as applying to every experiment, including the synthetic-label curves, which average 5 (MuJoCo) or 3 (Atari) runs.
  - [minor] s02b03: "a second network, the reward predictor" simplifies the method. The predictor is an ensemble of networks whose normalised outputs are averaged (c17). This is a harmless simplification for a short.
  - [minor] s02b03: The curved "predicted reward" arrow passes through the start of its own label, at full resolution and at phone size. The label is still readable.
  - [minor] s01b05: Each scene has a small "Christiano et al. (2017)" source tag at the left edge, about 20 px tall at 1080 px width (about 7 px at 360 px phone width). It is unreadable on a phone and repeats the larger citation line just below it. This is redundant but not misleading. It appears in every beat.
  - [minor] s05b01: The diagram shows clips A/B feeding the reward predictor with "Comparisons only at the start", but nothing marks the labels as automated, even though the heading says so. There is no person icon, so it does not imply human labels. The diagram is consistent with the narration, just less explicit.
  - [minor] s06b05: Review limitation. The video could not be played or listened to. Audio was checked with ffprobe durations and silencedetect: every selected WAV (9.68 to 16.24 s) fits inside its segment, pauses fall at the cuts, and narration ends at 128.6 s of 129.1 s. Captions were checked against word-timed cues and frames sampled at 2 fps, not by ear.
- Video: `out/short/video.mp4`; social copy and links: `short-package.yaml`.

## Media backups
- full backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- short backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- We'll update backups later; generation and authorized publication can continue.
- Queue: `automations/backlog/media-backups.md`; retry: `paper-video backup-pending`.

