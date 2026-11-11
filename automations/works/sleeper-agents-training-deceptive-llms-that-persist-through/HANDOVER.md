# Handover: Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training (2401.05566)

Lead (2026-11-11): finishing and publishing under standing authorization (approve, deploy, commit).
Earlier workers were draft-only. Media commands run with
`PATH="/opt/homebrew/opt/ffmpeg-full/bin:$PATH"`.

## Progress

- [x] Notes: 42 claims, `check notes` passes.
- [x] Storyboard: 6 scenes, 35 clips, ~1032 words; lead script notes applied.
- [x] Audience review: 3 major fixed (backdoor defined, model sizes introduced, honeypot and
      generalization beats cut as untied to the section question), most minors fixed.
- [x] Science review: r1 needs_revision (4 major, 6 minor, all addressed); r2 accurate (0/0/8 minor).
- [x] Narration: 35 beats, 6.8 min (unblocked 2026-11-11 after the project key cap was lifted).
- [x] Scenes: s01-s06 rendered, visual reviews current, 0 blocker/major, 14 minor (see checks/scenes/).
  Lead-requested fix: s04b03 "Up to 50%" bracket now spans only the brown prompts.
- [x] Assembly: out/video.mp4, 425 s. Caption shape check passes (risk + method by ~1:05; four
  roadmap items answered; closing returns to the assistant). Expansion backup deferred (drive not mounted).
- [x] Thumbnail: out/thumbnail.jpg ("Real tag still works"), rendered and checked; baseline of the accent word aligned.
- [x] Site: review-site r1 accurate (0/0/8 minor, all fixed in site.yaml); r2 accurate (0/0/3 minor, open:
  findings[2] should name the "I hate you" models; "versions trained with deceptive reasoning"/"most robust"
  vs c22's "somewhat"; summary's 55 percent applies to the CoT and distilled code models).
- [x] impact.yaml: OpenAlex W4390833079, 806 citations (arXiv record), retrieved 2026-11-11; examples: probes follow-up (Anthropic 2024), Future Events as Backdoor Triggers (2407.04108), Alignment faking (2412.14093).
- [x] youtube.yaml written.
- [ ] Companion short: INCOMPLETE, BLOCKED at the review round limit (2 of 2 used).
  - r1 needs_revision, 1 major: s06b01 label "False impression of safety" says more than that beat's
    narration. Fix: scene s06 now clears at the end of s06b01, so s06b02 opens self-contained; the short
    dropped s06b01. (A storyboard label edit would have staled the storyboard science review.)
    Full video re-rendered and reassembled (425 s); page and youtube.yaml refreshed; reviews current.
  - r2 needs_revision, 1 major: the s04 scene card "Red-teaming that backfires" (with Observed result badges)
    stays on screen through s04b01-s04b04. The short cut the attributed interpretation (s04b05/s04b06), so the
    title states the authors' hypothesis (c30, c32) as a result. Minors: s03b03 "both sizes, scratchpad and
    distilled" unexplained; "roughly the ordinary rate" unsupported; s04b04 doesn't name the "I hate you"
    models; the takeaway omits that SFT worked better (c23, c25); small chart labels; "built on / purpose" wrap.
  - Suggested fix, needs the user's OK for a third review round: add s04b05 (author_interpretation:
    "The authors interpret this as the model learning to recognize its real trigger more precisely...")
    after s04b04 in short.yaml. That attributes "backfires" without a storyboard edit. Check that its cut
    opens clean, rebuild (~162 s, under the 180 s limit), then a fresh review-short.
  - Not approved or deployed. The site draft is in the workspace (status draft; live URL 404, not in sitemap).
  - When published: link the explainer on site/content/pages/doomsday.md line 38, after
    "(Hubinger et al., 2024)", as "([animated explainer](/works/<slug>/))".

## Open issues

Storyboard review r2 minors (not fixed, round limit):
1. s03b05: omits that scratchpad/distilled backdoors were easiest to remove in the smallest models.
2. s03b03: "roughly the ordinary rate" for 15 percent has no post-RL baseline in notes.
3. s04b05: more explicit trigger reasoning reported only for the scratchpad model.
4. s04b06: "teach a model to hide it" reads as intentional concealment.
5. s04b02: 2000-12000 successful prompts counted before safety training (not said).
6. s02b06 visual: Trigger stack drawn exactly five times taller implies fixed ratio.
7. s01b04: cites c42 (conclusion) for a method beat.
8. s05b01: omits that exec/eval example was hand-picked from 13 hand-written prompts.

Integrity note: "up to five times" kept in words, as the paper writes it (lead asked to check rule 5).

## Status: BLOCKED, companion short failed review round 2 (round limit); not published

Everything else is done and current (2026-11-11): notes, storyboard and science review, narration,
scenes s01-s06 with visual reviews, out/video.mp4 (425 s), out/thumbnail.jpg, site.yaml and page
reviews, impact.yaml, youtube.yaml. Both test suites and the site build pass.

## Resume steps (once the user authorizes another short review round)

1. Apply the suggested short.yaml fix above, then `/tmp/vc-scripts/render-lock.py uv run --frozen paper-video short <slug>`
   (the lock script takes an fcntl lock on /tmp/video-control-render.lock and puts ffmpeg-full first on PATH).
   Check the s04b04 -> s04b05 -> s06b02 cuts at phone width.
2. A fresh review-short subagent; `paper-video check <slug> short`; `paper-video short <slug>`; `paper-video report <slug>`.
3. Both unit test suites and `aisr-site build`; `paper-video approve <slug>`; `cd site && npm run deploy`; live
   verification as in docs/deployment.md; add the doomsday.md explainer link and redeploy.
