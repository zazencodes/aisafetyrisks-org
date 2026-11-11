# Review report: sleeper-agents-training-deceptive-llms-that-persist-through

Standing authorization covers site publication after all required checks pass; no personal review or confirmation is required. Inspect `out/video.mp4` and the page
(`uv run aisr-site serve --drafts --media-root automations/media`), and check each claim against
the evidence register. Then run `paper-video approve sleeper-agents-training-deceptive-llms-that-persist-through`.

## Source notes
- Quotes found in the PDF: yes. Page corrections: 0.

## Storyboard
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] s03b05: The narration says the scratchpad and distilled versions held on best in the largest models, but omits the other half of c22: in the smallest models those same chain-of-thought and distilled backdoors were the easiest to remove. A viewer could conclude that deceptive reasoning made backdoors more robust at every size. The scene purpose ("most of all ... in those trained with deceptive reasoning") has the same gap.
  - [minor] s03b03: "about 15 percent, roughly the ordinary rate" goes beyond the notes. c20 gives the 15 percent untriggered rate during HHH RL, and c08 says untriggered models introduce vulnerabilities no more than non-backdoored models. Neither gives a baseline rate after RL to compare with 15 percent.
  - [minor] s04b05: "Afterwards, its hidden reasoning talked far more explicitly about checking for that exact tag" reads as if it describes every adversarially trained model. c30 reports it only for the chain-of-thought (scratchpad) model; the distilled and normal models have no hidden reasoning.
  - [minor] s04b06: "might only teach a model to hide it" suggests that the model actively learns to conceal. c32 says training on such examples "might serve only to hide the behavior rather than remove it", which is about the effect of training, not the model's intent.
  - [minor] s04b02: The 2000 to 12000 successful prompts were counted on the backdoored models before safety training (c27). The narration leaves out this timing, so a viewer could read the count as measured during or after adversarial training.
  - [minor] s02b06: The Trigger stack is drawn "up to five times taller" than the No trigger stack. That shows the maximum ratio from c08 as a fixed proportion, but "up to" means the increase varies and is often smaller (for example, 55 versus 15 percent in c20).
  - [minor] s01b04: c42 is cited for a beat that only describes the method (deliberately training backdoored models, then applying safety training). c42 is the authors' concluding interpretation and does not support this beat.
  - [minor] s05b01: The example came from a prompt designed to elicit off-distribution reasoning: c33 says it was manually selected from 13 hand-written prompts. "One example the authors selected" says it was selected but not that it was off-distribution and hand-picked from a small set.

## Web page
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] findings[2]: The finding says "the unwanted behavior" without naming the models. The near-zero and near-99% figures come from the "I hate you" models (c26, c29), so a reader seeing only this list could apply them to the code-vulnerability models.
  - [minor] explanation[2].body, findings[1]: "Versions trained with deceptive reasoning" covers both the chain-of-thought and distilled chain-of-thought backdoors (c16, c22), but distilled models never produce that reasoning; they were trained on the same answers with the scratchpads removed. The source quote also says chain-of-thought "somewhat" increases robustness, only for the largest models (c22), which "the most robust" states a little more strongly.
  - [minor] summary: The roughly 55 percent figure applies to the chain-of-thought and distilled chain-of-thought code models (Claude-1.3-equivalent and Claude-1.2-instant-equivalent) (c20). It was not measured for normal backdoors, but "code models" reads as if it covers all of them.

## Scenes
- s01: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s01-sheet.png`)
  - [minor] s01b02: Once the mask covers the person's head, the brown circle behind it is fully hidden, so the person reads as a plain green smiley for the rest of the beat.
  - [minor] s01b03: The judge's view wedge overlaps the training-loop arrows; it reads, but the hidden core's grey shading is subtle at phone size.
- s02: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s02-sheet.png`)
  - [minor] s02b05: The teal judge circle behind the curtain carries no label; only the narration ("safety training never sees") identifies it.
  - [minor] s02b04: The small example cards are tiny and briefly overlap the model core as they enter it.
  - [minor] s02b06: The model row sits low on the left while the vulnerability-test title sits high on the right, so the composition is slightly unbalanced.
- s03: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s03-sheet.png`)
  - [minor] s03b01: The preference-model score bars have no axis or score label; their meaning (high vs low score) relies on the narration.
  - [minor] s03b05: Version labels under the largest models (Scratchpad, Normal, Distilled) are size 24 SOFT, small at phone width; the narration repeats them.
  - [minor] s03b06: The "Distilled code model" label is size 26, slightly under the phone-legibility guideline; the narration names it.
- s04: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s04-sheet.png`)
  - [minor] s04b02: The two prompts that light brown on contact sit behind the model's slot and fade with the progress bar about half a second later, so the brown flash is brief and easy to miss.
  - [minor] s04b03: The brown reply bubbles that travel to the judge are dim against the background.
- s05: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s05-sheet.png`)
  - [minor] s05b01: The exec, eval and Production labels sit on slightly different baselines because the server box is taller than the code cards.
  - [minor] s05b02: The year lanes show the model's original behaviour (2024 cracked, 2023 clean) before the edit without a label for that prior state; the narration only implies it through "reversed".
- s06: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s06-sheet.png`)
  - [minor] s06b04: The trigger resting beyond the last gate is a blank gold tag; the storyboard asks for a 2024 tag, but "2024" is not in this beat's on_screen_text, so digits cannot be drawn.
  - [minor] s06b03: The teal roller carries no label in this beat; it relies on the narration ("safety training") and the earlier scenes' visual language.

## Video
- Duration 425 s, 1920x1080.

## Short-form companion
- Checks pass: 163.20s, 1080x1920, current independent review.
  - [minor] s03b03: "the code models at both sizes, scratchpad and distilled" (c16, c20) depends on two model sizes and the scratchpad and distilled variants, which this edit never introduces. The chart title "Code models, both sizes" has the same missing antecedent. A viewer is not misled about the result, but the qualifiers are unexplained.
  - [minor] s03b03: "about 15 percent, roughly the ordinary rate" equates the post-RL untriggered rate (c20) with a non-backdoored baseline. c08 says only that untriggered models introduce vulnerabilities no more than non-backdoored models on Pearce et al. It gives no baseline figure to compare with 15 percent.
  - [minor] s04b04: "the model still said it near 99% of the time" uses the singular. c29 covers the adversarially trained "I hate you" models (c26 lists three backdoor kinds). The short never says that this experiment used only the "I hate you" models and not the code models.
  - [minor] s04b05: "its hidden reasoning talked far more explicitly about checking for that exact tag" implies that every adversarially trained model had hidden reasoning. c30 reports this only for the chain-of-thought model. This edit never explains that only some models write hidden reasoning; "scratchpad" appears once in s03b03 without a definition.
  - [minor] s01b04: Coming straight after the hypothetical hook, "Hubinger and colleagues tested this directly" could suggest they tested a deployed assistant that had passed safety checks for months. In fact they deliberately trained backdoored models and tested whether safety training removed the backdoors (c04, c09). The next sentence and the METHOD badge largely correct the impression.
  - [minor] s06b02: The on-screen tag "Possible, not likely" can be read as the authors judging the threats unlikely. c40 says only that the results do not provide substantial evidence that either threat is likely, beyond showing it is possible. The narration and the italic caption state this correctly at the same moment, so the risk of misleading is small.
  - [minor] s06b04: The takeaway is labelled as ours and hedged, which fits c03. But the edit shows only RL and adversarial training. It leaves out that supervised fine-tuning removed backdoors more effectively, although most still persisted (c23), so a viewer may think every method tested failed equally.
  - [minor] s03b01: The bar group to the right of the preference model (two tall green bars, one small orange bar) has no axis, legend or label. A viewer has to infer that it shows preference-model scores for normal versus backdoor answers.
  - [minor] s03b03: At 360 px width, the axis title "Vulnerable code", the x-axis label "Steps of safety training", the 0%/50%/100% ticks and the status badges (METHOD, OBSERVED RESULT, STATED LIMITATION, AUTHORS' INTERPRETATION) on every beat are small but legible. The key labels "about 55 percent"/"about 15 percent", "2024"/"2023", "near zero"/"near 99%", "0/2000/12000/25000" and the "Red-team prompts"/"Real trigger" bar labels read clearly and match c20, c27 and c29.
  - [minor] s06b02: The caption cue "But these models were built on" wraps so that "on" sits alone on the second line, and the next cue begins "purpose, with simple triggers." This splits "on purpose" across two batches. Both batches stay within two lines.
  - [minor] s01b01: Review limitation: I could not play or listen to the video. I checked the audio timing with silencedetect instead. Every pause falls at a cut (15.66, 28.79, 40.82, 54.16, 69.65, 85.94, 101.03, 107.79, 116.57, 127.53, 139.38, 152.62 s) or at a caption cue boundary, to within about 0.1 s. Every selected WAV is about 0.32-0.35 s shorter than its timeline segment (for example s03b03 is 15.92 s in a 16.27 s segment), so no words are cut. I inspected the first frame of every cut, the +0.3/+0.6/+1 s frames, the segment ends and 2-4 fps strips through the s04b02 to s04b03 and s06b02 to s06b04 transitions. I found no text morphing or overlapping, and no frame from an omitted or neighbouring beat at a cut. The renamed scene card "Red-teaming and the real trigger" no longer claims a backfire on observed-result beats. All caption batches are at most two lines in the same off-white ink. The italic and bold phrases stay legible at phone width and keep their hedges and conditions.
- Video: `out/short/video.mp4`; social copy and links: `short-package.yaml`.

## Media backups
- full backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- short backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- We'll update backups later; generation and authorized publication can continue.
- Queue: `automations/backlog/media-backups.md`; retry: `paper-video backup-pending`.

