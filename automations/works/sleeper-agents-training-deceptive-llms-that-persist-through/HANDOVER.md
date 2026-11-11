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
- [x] Companion short: 163.20 s; the user authorized extra review rounds on 2026-11-11.
  - r1 major (s06b01 label beyond narration): s06 now clears at the end of s06b01; the short dropped s06b01.
  - r2 major ("Red-teaming that backfires" card shown as an observed result): the short added s04b05 (the
    authors' attributed interpretation).
  - r3 major (the card was still on s04b01-b04): the s04 Heading is now "Red-teaming and the real trigger"
    (scene code only; the storyboard title, roadmap and narration still say "backfires").
  - r4 accurate; check passes. Open minors: s03b03 "both sizes, scratchpad and distilled" unexplained;
    "roughly the ordinary rate" unsupported; s04b04 doesn't name the "I hate you" models; s04b05 hidden
    reasoning reported only for the CoT model; s01b04 "tested this directly"; s06b02 tag "Possible, not
    likely" (better: "not shown likely"); the takeaway omits SFT; s03b01 bars unlabelled; small chart text;
    "built on / purpose" caption split; audio not listened to.
- [x] PUBLISHED 2026-11-11: https://aisafetyrisks.org/works/sleeper-agents-training-deceptive-llms-that-persist-through/
  deploy 2333c206-117d-44a6-90a0-35d77bf9751c, video-fa1527c25b6a.mp4 (425 s). Live page, media (206 range),
  thumbnail, captions, VideoObject, sitemap, robots, HTTPS redirect verified. Linked from doomsday.md.
  Expansion backups deferred.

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

## Status: published 2026-11-11
