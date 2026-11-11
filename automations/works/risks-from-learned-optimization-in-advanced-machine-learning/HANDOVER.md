# Risks from Learned Optimization — handover (READY FOR APPROVAL)

Worker: video-rlhf (lead: make-videos). Ingest was done centrally by the lead. This worker did not
approve, deploy, commit or push. The lead approves and deploys.

## Final

The lead's final review passed; the lead is approving and publishing. This worker made no site
regeneration or changes to the work after that point.

Final outputs (relative to this directory): `out/video.mp4` (469 s), `out/captions.vtt`/`.srt`,
`out/thumbnail.jpg`, `youtube.yaml`, `site.yaml`; short `out/short/video.mp4` (141.50 s),
`out/short/cover.jpg`, `out/short/captions.vtt`/`.srt`, `short-package.yaml`, `short.yaml`,
`short-review.yaml`. All minor notes are under "Open issues" below.

## Readiness record

READY FOR APPROVAL, recorded here because the lead's UI is blocked on the credit-cap question and the
CLI cannot deliver messages to it. I re-verified after the lead's note:
`paper-video check ... short` -> "short checks pass: 141.50s, independent science/visual review
recorded"; `paper-video report` regenerated with 0 blocker/major entries. The lead has independently
read the full captions end to end (shape passes) and inspected the s01/s04 frames. The companion
paper (deep-reinforcement-learning-from-human-preferences) was approved and deployed by the lead; this
worker did not regenerate its site content afterwards.

## Status

All required outputs exist and are current. `paper-video report` shows the notes, storyboard, page,
all six scenes and the short as passing. There are no blocker or major issues; only minor ones remain.

- Full video: `out/video.mp4`, 469 s, 1920x1080, 60 fps. Captions: `out/captions.vtt`, `.srt`.
- Thumbnail: `out/thumbnail.jpg` ("Aligned only in training?"; the hypothetical deployment path is dashed).
- Page source: `site.yaml`. Generated page:
  `site/content/works/risks-from-learned-optimization-in-advanced-machine-learning/work.yaml` (26 claims cited).
  Impact: `.../impact.yaml`.
- YouTube: `youtube.yaml` (copy in `youtube-copy.yaml`).
- Short: `out/short/video.mp4`, 141.50 s, 1080x1920. Cover `out/short/cover.jpg`. Captions
  `out/short/captions.vtt`/`.srt`. Package `short-package.yaml`. Edit `short.yaml`. Review `short-review.yaml`.
- Narration: 37/37 clips cached (7.5 min). No further credits needed.
- Report: `checks/report.md`. Preview: `uv run --frozen aisr-site serve --drafts --media-root automations/media`.

## Checks run

- Notes: 45 claims, all quotes found. The brief's 20-45 claim limit is respected; the first draft had
  55 claims and was merged down.
- Storyboard: audience review 1 round (3 majors fixed); lead script review (4 points: 2019 anchor,
  "machine-learning systems", in-framework attribution, toy-grid-only 0.61) applied; science review
  r1 accurate (8 minor, fixed), r2 accurate (0 major, 4 minor).
- Scenes s01-s06: rendered, 0 layout problems, current keyed visual reviews, 0 blocker/major. Shared
  colours across scenes: star #E8C547, diamond #D45FA8.
- Caption shape check: pass. The risk is framed by about 0:50, the paper and its question by 1:12; each
  chapter answers its item; the closing returns to the cleaning robot with the 2019-anchored evidence boundary.
- Page science review: r1 accurate (3 minor, fixed); r2 accurate (0 major, 2 minor).
- Short: 11 segments. I added s03b03 after self-checking the sheet, because the maze diagram from that
  omitted beat appeared unexplained at the s03b04 cut. Independent review r1 accurate; check
  passes: "short checks pass: 141.50s, independent science/visual review recorded".
- impact.yaml preview, built to a temporary directory: "419 citations" renders with OpenAlex attribution;
  the "Why this paper matters today" section renders; the draft is noindex. The shared `site/dist` was not touched.
- Tests (run for paper 1, same tree): site 3 OK, automations 46 OK.

## impact.yaml

- Examples: Langosco et al. 2021 (2105.14111), which states that goal misgeneralization is distinct
  from mesa-optimization, and Hubinger et al. 2024, Sleeper Agents (2401.05566), which credits this
  paper with introducing deceptive instrumental alignment and uses deliberately constructed backdoors.
  Passages were checked against the PDF text.
- Citations: OpenAlex `W2948625193`, 419, retrieved 2026-11-11. The arXiv record's authors and location
  match the paper.

## Backups

Deferred: Expansion is not mounted. The pipeline recorded the full and short exports in
`automations/backlog/media-backups.md`, and local files are retained. Retry with
`uv run --frozen paper-video backup-pending`.

## Open issues (all minor)

Storyboard science review 2:
1. s01b02/s01b03/s06b01 are labelled future_scenario; the reviewer suggests hypothesis (the on-screen
   "Hypothetical" tag is present).
2. s03b04 dashed path: addressed in scene code (it stays dashed, with the "Hypothetical" tag); the
   review text predates the scene.
3. s06b04: the takeaway says "a model"; the argument concerns mesa-optimizers (the narration attributes it to the authors).
4. Thumbnail path: addressed (the deployment path is drawn dashed).

Page science review 2:
1. explanation[4]: "updates after a mistake" should say "after a defection" (c40).
2. findings[3]: the 0.61 finding says "in the toy grid" but doesn't mention the absent-minded-driver
   derivation or the assumption that the agent knows the setup.

Short review 1: "capabilities would generalize" is stronger than the paper's "might" (c15); "cares
about what happens beyond the current round of training" simplifies c31; the takeaway could add "on the
training data"; leftover section headings from the long video ("Two gaps…", "Back to the cleaning robot",
"A robot that cleans…") stay on screen in the short; the s06b02 opening shows 0.3 s of fading robot
panels; the small in-scene source mark is unreadable at 360 px; the reviewer could not listen to the audio
(silences and durations were checked instead).

Scene visual reviews: s01 (2), s02 (2), s03 (2), s04 (4), s05 (2), s06 (2) minor items, mostly
phone-size detail or hairlines crossing outlines; see `checks/report.md`.

Shape failures: none.
