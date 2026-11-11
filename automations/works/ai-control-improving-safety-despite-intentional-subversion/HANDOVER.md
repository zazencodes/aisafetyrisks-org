# Handover: AI Control: Improving Safety Despite Intentional Subversion (2312.06942)

Worker: video-control (lead: make-videos). Draft-only for lead approval; this worker does not
approve, deploy or commit. Media commands run with
`PATH="/opt/homebrew/opt/ffmpeg-full/bin:$PATH"` (default ffmpeg lacks the subtitles filter).

## Progress

- [x] Notes: `notes.yaml`, 45 claims, `check notes` passes.
- [x] Storyboard: 7 scenes, `check storyboard` passes (~1192 narration words).
- [x] Audience review (2 major fixed; most minors fixed). Lead script notes (4) applied.
- [x] Science review (storyboard): r1 needs_revision (1 major, 8 minor, all addressed); r2 accurate (0/0/5 minor, left open per round limit).
- [x] Narration: 8.7 min, 44 beats (ElevenLabs eleven_v4, cached in audio/).
- [x] Scenes: all 7 rendered, 0 layout problems, 0 blocker/major; 20 minor visual issues listed by `paper-video render` (e.g. small diagrams/labels at phone width, blank beat end frames by design, crowded defer points in s05b02).
- [x] Assembly: out/video.mp4, 544 s (9:04, above the 5-8 min target). Backup deferred (Expansion not mounted; row in media-backups.md). Caption shape check passes: risk + paper by 1:02, each roadmap item answered, closing returns to opening.
- [x] Thumbnail: out/thumbnail.jpg ("Three fifty-four is odd"), checked at 320px.
- [x] Site: `paper-video site` ok (17 claims cited, above the ~8 guidance). Site review r1 accurate (0/0/7 minor; no second round needed).
- [x] impact.yaml drafted: OpenAlex W4389714039, 255 citations, retrieved 2026-11-11 (arXiv record;
      authors, arXiv location and DOI match). Examples: Ctrl-Z (2504.10374), control safety case
      sketch (2501.17315), Subversion Strategy Eval (2412.12480); passages copied from arXiv abstracts.
- [x] YouTube: youtube.yaml written.
- [x] Short: out/short/video.mp4, 177.8 s, 14 beats; cover/captions in out/short/; short-package.yaml refreshed; backups deferred.
  - r1: 1 major visual (H/gate from omitted beats at s02b07 cut) -> fixed in source scene s02.
  - r2: 2 major (unscaled usefulness definition vs rescaled numbers; s03b05 label collision).
  - r3 (extra round authorized by lead): accurate, 0 blocker/major; `check short` passes.

## Status: READY FOR APPROVAL (lead approves/deploys)

`paper-video report` clean: storyboard + site reviews accurate and current, 7/7 scenes pass, short passes.
Site + automations unit tests OK; `aisr-site build` OK (2026-11-11). Not approved, deployed or committed by this worker.
Manual check still for lead: impact.yaml citation count (255, OpenAlex) beside "Original paper" in preview.
Deferred: Expansion backups (full + short) in automations/backlog/media-backups.md.

## Open issues

Storyboard review r2 minors (not fixed, round limit):
1. s02b01: backdoor definition omits that GPT-4 must be able to construct the exploit.
2. s03b02: trusted-only 100% safety omits evidence basis (120 problems, no exploit of GPT-3.5 bugs).
3. s03b05: "More problems do not help" broader than paper's "constant at large scale".
4. s07b01: "measured 92%" omits "against the best attack the researchers found".
5. s01b03: labelled threat_model; content is definition + statement about past research.

Thumbnail: storyboard headline "354 is odd" contains digits, which the thumbnail checker forbids;
the thumbnail spells it "Three fifty-four is odd" (same meaning) to avoid invalidating storyboard review r2.

Site review r1 minors (open):
1. explanation[2]: "attacker can wait until the audits end" implies the attacker knows when auditing stops; it backdoors at random with a small probability (c19, c12).
2. explanation[3]: thresholds (10%, 20%) and 97% usefulness missing next to figures.
3. summary: trusted editing 92%/94% missing its 20% threshold.
4. explanation[4]: untrusted-monitoring sentences should also cite c29, c30, c32, c33.
5. explanation[0]: cite c07 (backdoor) and c02 (research question).
6. explanation[1]: cite c11 (labor budget) and c17 (rescaling).
7. limitations: add auditing worked very well (c14) and no training/white-box techniques (c40).

## Extra short revision (round 3), authorized by lead

Why: short review r2 (the workflow's last round) found 2 major issues that block publication,
(1) unscaled usefulness definition next to rescaled numbers and (2) the s03b05 label collision.
The lead authorized one focused extra revision and independent review under the completion scope.
Changes: s03b01 (existing rescaling narration) added; hook s01b02 -> s01b01 and limitation s07b03 ->
s07b04 to stay under 180 s with whole beats; s03b02 heading "Safe, but low scaled usefulness";
description states the scale; s03 scene label layout fixed by a scene agent. No new narration.

Short review r3 minors (open): s03b02/s03b03 trusted labor not said to be simulated by GPT-4; s04b01 drops "roughly" from top 2%;
s07b04 "also" points to a cut beat and playing-dumb sentence not attributed; same-problems and easy-audit caveats only in
scope label/description; s02b07 unvalued usefulness bar fill; s03b02 unlabelled H box; s01b04 leftover section label and
double citation in portrait frame; s07b04 "Growing gap" label early; small chart labels; reviewer could not listen to audio.
Long video: 544 s (above 5-8 min target); 20 minor scene visual issues listed in `paper-video render`.
