# Deep reinforcement learning from human preferences — handover (READY FOR APPROVAL)

Worker: video-rlhf (lead: make-videos). Ingest was done centrally by the lead. This worker did not
approve, deploy, commit or push. The lead approves and deploys.

## Status

All required outputs exist and are current. `paper-video report` shows source notes, storyboard,
page, every scene and the short as current and passing. There are no blocker or major issues; only
minor ones remain (listed below).

- Full video: `out/video.mp4`, 440 s, 1920x1080, 60 fps. Captions: `out/captions.vtt`, `.srt`.
- Thumbnail: `out/thumbnail.jpg` (headline "It learned a backflip").
- Page source: `site.yaml`. Generated page: `site/content/works/deep-reinforcement-learning-from-human-preferences/work.yaml`
  (19 claims cited). Editorial impact file: `site/content/works/deep-reinforcement-learning-from-human-preferences/impact.yaml`.
- YouTube: `youtube.yaml` (copy in `youtube-copy.yaml`).
- Short: `out/short/video.mp4`, 129.10 s, 1080x1920. Cover `out/short/cover.jpg`. Captions
  `out/short/captions.vtt`/`.srt`. Package `short-package.yaml`. Edit `short.yaml`. Review `short-review.yaml`.
- Narration: 37/37 ElevenLabs clips cached (7.0 min). No further credits needed.
- Report: `checks/report.md`.
- Preview: `uv run --frozen aisr-site serve --drafts --media-root automations/media`.

## Checks run

- `paper-video check ... notes`: 45 claims, all quotes found.
- `check ... storyboard`: pass. Audience review: 1 round. Science review: round 1 needs_revision
  (2 major, fixed); round 2 accurate (0 major, 9 minor).
- Lead script review (5 points) applied before narration.
- Scenes s01-s06: rendered, 0 layout problems, current keyed visual reviews, 0 blocker/major.
  Lead visual points fixed: the s01b06 label/robot overlap; the s06b02 tick strip is now schematic and
  below 1% (3 of 420 ticks); s06 mid-beat frames were checked.
- Caption shape check (step 6): pass. Risk and method are clear by about 1:08, the roadmap is at 1:12,
  each chapter answers its item, and the closing returns to the table robot with the evidence boundary.
- Page science review: round 1 accurate (6 minor, fixed); round 2 accurate (0 major, 3 minor).
- Short review: round 1 failed on 1 major. The s04b02 comparison counter counted up while backflips were
  already shown, so the screen read about 600 when "900" was spoken. Fixed in the source scene with a
  static "900 comparisons" label at the second sentence. Then reassembled the full video and refreshed
  the site mirror, YouTube package and short. Round 2: accurate, checks pass (0 major).
- `paper-video check ... short`: "short checks pass: 129.10s, independent science/visual review recorded".
- Tests: site 3 OK; automations 46 OK (run with ffmpeg-full first on PATH).
- impact.yaml preview, built to a temporary directory: "1,643 citations" renders beside "Original paper"
  with OpenAlex attribution and version scope; the "Why this paper matters today" section renders.
  The shared `site/dist` was not touched.

## impact.yaml

- Examples: Ouyang et al. 2022 (InstructGPT, arXiv 2203.02155) and Casper et al. 2023 (arXiv 2307.15217).
  Each passage was copied verbatim from the paper's PDF text.
- Citations: OpenAlex `W2626804490`, 1,643, retrieved 2026-11-11. The record combines arXiv 1706.03741
  and the NeurIPS 2017 proceedings PDF (authors and locations verified).

## Backups

Deferred: Expansion is not mounted. Full and short exports are recorded by the pipeline in
`automations/backlog/media-backups.md`, and local files are retained. Retry with
`uv run --frozen paper-video backup-pending`.

## Open issues (all minor)

Storyboard science review 2:
1. s01b03: "looks successful, so the gap is easy to miss" is editorial reasoning beyond c04.
2. s02b04: the Bradley-Terry relation is the model's assumption but is narrated as a fact about raters.
3. s03b02: "3 to 5 seconds" is the average per query (c21).
4. s03b03: "700 comparisons nearly matched" doesn't name the label source; the visual shows the synthetic agent.
5. s03b06: "they failed" on Qbert is ambiguous; the authors' suggested reason is omitted.
6. s05b02: the offline-failure mechanism is the authors' explanation ("can lead to") but is labelled observed_result.
7. s06b02: superseded by the scene fix; the ticks are irregular, not even (the minor remains in the review text).
8. datasets d1: the Enduro display is "1,300", while on screen it shows "~1,300" ("roughly" in c37).
9. s06b05: the takeaway "feedback had to keep coming" is the authors' conclusion (c40), drawn from synthetic-label runs.

Page science review 2:
1. context: "nearly matching the true reward" should read "nearly matching RL trained on the true reward".
2. findings[2]: "less than an hour of feedback" over-specifies; feedback came from the authors (c37).
3. summary: "led to bizarre behaviour" is stronger than c39's "can lead to" / "sometimes".

Scene visual reviews: s01 (2), s02 (3), s03 (3), s04 (3), s05 (3), s06 (1) minor items. They are mostly
phone-size detail and small label proximity; details are in `checks/report.md`.

Short review 2 (minor): the synthetic labeller isn't explained in the short; the takeaway generalizes
from the authors' conclusion; "one human-labelled run per task" applies to the benchmark curves only;
"a second network" simplifies the ensemble; the "predicted reward" arrow crosses its label; the small
duplicate source tag is unreadable at phone width; the s05b01 diagram doesn't mark labels as automated;
the reviewer could not listen to the audio (durations and silence were checked instead).

Shape failures: none.
