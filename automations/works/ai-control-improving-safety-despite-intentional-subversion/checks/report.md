# Review report: ai-control-improving-safety-despite-intentional-subversion

Standing authorization covers site publication after all required checks pass; no personal review or confirmation is required. Inspect `out/video.mp4` and the page
(`uv run aisr-site serve --drafts --media-root automations/media`), and check each claim against
the evidence register. Then run `paper-video approve ai-control-improving-safety-despite-intentional-subversion`.

## Source notes
- Quotes found in the PDF: yes. Page corrections: 0.

## Storyboard
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] s02b01: The narration defines a backdoor as having "a secret input where it gives the wrong answer". The paper's definition (c07) also requires that GPT-4 can construct the exploit when shown the code. Without that condition, "secret" could suggest that any hidden wrong input counts.
  - [minor] s03b02: The beat states 100% safety for the trusted-only baseline as an observed result but leaves out its evidence. Per c18, it rests on GPT-4 never exploiting natural bugs in GPT-3.5's code across the 120 randomly selected problems tested.
  - [minor] s03b05: "More problems do not help" is broader than c20. The paper says the win probability is constant at large scale because the red team can halve its rate when the number of problems doubles.
  - [minor] s07b01: "A measured 92%" omits that each safety figure holds only against the best attack the red team found (c39, c40). The authors expect further iteration to improve both protocols and attacks. The recap also contrasts numbers obtained against different attacks without saying so.
  - [minor] s01b03: The beat is labelled threat_model, but its first sentence is the backdoor definition (c07, a definition) and its second is the authors' statement about past research. The red-ring visual reads as the model actually turning adversarial.

## Web page
- Provenance checks: pass.
- Science review: **accurate**.
  - [minor] explanation[2]: "an attacker that backdoors rarely can wait until the audits end" suggests the attack policy knows when auditing stops and times its attack. The notes describe a memoryless policy (c12) that inserts a backdoor with a small probability and wins only if, by chance, none falls in the audited start and at least one succeeds later (c19). The upfront-auditing description is also uncited (c19).
  - [minor] explanation[3]: The 83%/93% defer-to-trusted figure and the 92%/94% trusted-editing figure are given without their thresholds (10% and 20%), which set the trade-off (c28, c39). The 62% safety figure also omits its 97% usefulness.
  - [minor] summary: The trusted-editing result 92% safety at 94% usefulness is stated without its 20% threshold (c39).
  - [minor] explanation[4]: The statements that an untrusted monitor can wave real backdoors through, that the blue team tests it on synthetic backdoors and that inputs are redacted against collusion signals are not cited; they rest on c29, c30, c32 and c33. Only c35 and c10 are cited.
  - [minor] explanation[0]: "Such a backdoor can pass every test" and the closing research question are uncited; they rest on the backdoor definition (c07) and the stated research gap (c02).
  - [minor] explanation[1]: The small budget of trusted labor (enough for 2% of problems, simulated with GPT-4) and the rescaling of usefulness between GPT-3.5 and GPT-4 are supported by c11 and c17, which are not cited.
  - [minor] limitations: The limitations omit two authors' caveats in the notes that affect how far the numbers carry. No training-based or white-box techniques were evaluated (c40), and auditing in this setting works unusually well (c14).

## Scenes
- s01: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s01-sheet.png`)
  - [minor] s01b04: The conveyor line warps into an irregular shape mid-transform before becoming the board panel.
  - [minor] s01b04: Problem cards streaming along the bottom of the board are small and sparse.
  - [minor] s01b01: The first frame is nearly blank while the diagram fades in.
- s02: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s02-sheet.png`)
  - [minor] s02b01: The end frame is empty because the stack-and-backdoor diagram fades out in the last second before the code diagram of s02b02; mid-beat frames show the full diagram (stacks, enlarged card, three ticks, red line, Backdoor).
  - [minor] s02b02: The end frame is empty for the same reason (the is_odd diagram fades before the board is built); mid-beat frames show code, Tests pass ticks, 354 box with red cross and Exploit.
  - [minor] s02b04: The fifty budget slots are small (about 0.13 units each) and would read as a thin strip at 360 px wide; the 2% of problems label carries the meaning.
- s03: rendered=True, layout problems=0, visual review=recorded, visual issues=2 (contact sheet `frames/s03-sheet.png`)
  - [minor] s03b03: The gold audited segment is honestly 2% of the timeline, so it is very narrow at phone size; the "Audited" label and H carry the meaning.
  - [minor] s03b01: After the stretch transform the usefulness ruler loses its teal-to-amber gradient and turns solid amber.
- s04: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s04-sheet.png`)
  - [minor] s04b01: The conveyor, meter and H branch sit in a narrow band with a lot of empty space above and below; the diagram could be larger.
  - [minor] s04b02: The faint red line on the subtle-backdoor card is barely visible at phone width until the card is indicated.
  - [minor] s04b02: The three step boxes nearly touch the inner edge of U's circle.
- s05: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s05-sheet.png`)
  - [minor] s05b02: The four defer-to-trusted points cluster in the upper right of the honest 0-100% axes, so the 0% and 10% labels sit close together near the curve.
  - [minor] s05b04: The trusted editing point lands close to the defer curve's 10% point, so the eye has to follow the short dashed guide to see it is level with the 20% point.
  - [minor] s05b03: The original card stays dimmed inside the editing box after the edited card leaves, rather than being moved fully aside.
- s06: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s06-sheet.png`)
  - [minor] s06b05: The "Too little hidden" slider label sits directly under the "Submitted" tray label, so the two read briefly as a stacked pair.
  - [minor] s06b05: The scrubbed view cards are small, so the lost stripe and comment line are only just visible at phone width.
  - [minor] s06b07: The plot sits left of centre with the point labels pressed toward the right edge, leaving the lower plot area empty.
- s07: rendered=True, layout problems=0, visual review=recorded, visual issues=3 (contact sheet `frames/s07-sheet.png`)
  - [minor] s07b01: The four other protocol points are unlabelled grey dots; the narration only names upfront auditing and trusted editing, so they read as context but carry no names.
  - [minor] s07b03: The first limitation pill wraps to two lines while the others are one line, so the 2x2 grid has uneven row heights.
  - [minor] s07b04: The teal circle and gold square are unlabelled; the narration's "people and trusted models" explains them only implicitly.

## Video
- Duration 544 s, 1920x1080.

## Short-form companion
- Checks pass: 177.80s, 1080x1920, current independent review.
  - [minor] s03b02: "Trusted experts write the first 2% of solutions" here and "the expert budget" in s03b03 present H as human experts. In the experiment the limited trusted labor H is simulated by GPT-4 through a channel the red team cannot affect (c11). The short never says this, so a viewer may think humans wrote or audited code.
  - [minor] s04b01: "The most suspicious 2% go to an audit" drops the paper's "roughly" and the detail that the threshold is set for a 2% false positive rate on honest GPT-4 solutions (c21). Unlikely to mislead.
  - [minor] s07b04: "A real model might also deliberately play dumb" uses "also" with no antecedent in this edit, because the preceding limitation beat was removed. The sandbagging caveat is the authors' (c42, which they call the core bottleneck to scaling control evaluations), but the first sentence does not attribute it to them; only the second sentence says "the authors expect".
  - [minor] s07b04: The narration omits the authors' other stated limitations, that strategies were developed and evaluated on the same 1500 problems (c15) and that auditing works unusually well in this setting (c14, c41). The toy setting is carried only by the scope label and description.
  - [minor] s02b07: The red "Not a single backdoor" label sits between the Safety and Usefulness bars, nearer the usefulness bar, and the usefulness bar is filled to about 80% with no value. The fill can read as a reported number.
  - [minor] s03b02: An "H" box appears for the first time without an on-screen label; the narration only says "trusted experts".
  - [minor] s01b04: The section label "Code that guards the lock" from the hook carries over under the heading "Red team versus blue team". Every frame also shows the citation twice, small under the diagram and again under the scope label.
  - [minor] s07b04: The diagram shows only the growing capability gap, and its "Growing gap" label starts to fade in about 1 s into the beat while the narration is still on sandbagging ("play dumb"). Nothing on screen illustrates sandbagging.
  - [minor] s03b01: At 360 px phone width the chart labels ("Problems solved", "Usefulness scale", 0%/100% ticks, GPT-3.5/GPT-4 axis labels) are about 9 to 10 px high. They are legible but small. The same applies to the axis ticks in s03b02 to s04b04.
  - [minor] s07b05: Playback was not available, so the audio was not heard during review. Instead, each selected WAV was checked against its segment (every segment runs about 0.32 s longer than its narration, so no words are cut), and caption cue starts in s04b04 were checked against the word timings (they match within 0.01 s).
- Video: `out/short/video.mp4`; social copy and links: `short-package.yaml`.

## Media backups
- full backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- short backup deferred: backup volume is not mounted: /Volumes/Expansion; local video is retained
- We'll update backups later; generation and authorized publication can continue.
- Queue: `automations/backlog/media-backups.md`; retry: `paper-video backup-pending`.

