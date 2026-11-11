# Handover: Scaling Monosemanticity (Templeton et al. 2024)

Worker: video-emergent (lead: make-videos). Ingested centrally (author-uploaded arXiv 2605.29358v1; cite original 2024-05-21 research date). Lead (2026-11-11): finishing and publishing under standing authorization; earlier workers were draft-only.
Media commands run with `PATH="/opt/homebrew/opt/ffmpeg-full/bin:$PATH"`.

## Progress
- [x] Notes: `check notes` passes, 45 claims.
- [x] Storyboard: `check storyboard` passes (6 scenes, 39 clips, 1192 words). Lead read-through fixes applied (tokens, observed/maximum activation wording, "did not in that example", s01b01 wording).
- [x] Audience review: 3 major (clamp undefined, forget-word setup, test-set jargon) fixed; most minors applied.
- [x] Science review: r1 needs_revision (0 blocker, 1 major: "deception" label on forgetting case -> "false answer"; 12 minor all applied incl. thumbnail headline "Says it's the bridge", new s03b09 split). r2 accurate (0 blocker, 0 major, 8 minor; not fixed per workflow): logline steering sounds general; s03b04 omits non-representative caveat + "around a thousand" in words; s03b07 omits random 1M-SAE sample, d2 note says "Pearson" (not in notes); s03b09 map visual may read geographic; s04b05 "turning up" honesty feature (notes say clamped); s04b08 label mixes observed+interpretation, "such features" narrows; s05b02 "encouraging sign" in narrator voice; s06b03 "many concepts ... turned up or down" overgeneralises.
- [x] impact.yaml: 3 primary-source examples (2406.04093 Gao et al.; 2408.05147 Gemma Scope; 2501.17148 AxBench challenge) with verbatim abstract passages. Citation: OpenAlex W7162776923 = 37 (record for the 2026 arXiv upload; no separate record for the May 2024 original located; coverage of citations to the original is uncertain, per lead wording). Semantic Scholar API returned 429 on 4 attempts and its web page 403, so no second index was consulted.
- [x] Thumbnail: out/thumbnail.jpg rendered, headline readable at small size.
- [x] youtube.yaml written.
- [x] Narration: 40 beats, 8.2 min (unblocked 2026-11-11 after the project key cap was lifted).
- [x] Scenes: s01-s06 rendered, visual reviews current, 0 blocker/major, minors in checks/scenes/.
  Lead-requested fix: s02b01 invented context names (Recipes, Law, Korean...) replaced by wordless shapes.
- [x] Assembly: out/video.mp4, 509 s. Caption shape check passes. Expansion backup deferred (drive not mounted).
- [x] Site: site.yaml written (595 words). review-site r1 accurate (0/0/2 minor, both fixed); r2 accurate
  (0/0/5 minor, open): explanation[2] should note showcased features are not representative (c13);
  explanation[3] clamping caveat generalises c35 (hateful features) to all clamped features, unattributed;
  explanation[0] "feared" vs c02 "might not scale"; explanation[1] figures hold for all three SAEs (c08);
  limitations[1] "handful" understates the steering demos and omits the small linear-probe comparison (c41).
- [x] Companion short: 149.40 s, 11 beats; review r1 accurate, check passes. Minor: s04b01 omits the
  authors' "features existing ≠ dangerous" caution; s03b02 bridge feature hand-picked (unstated);
  "Dangerous information" label vs narration "dangerous or criminal information"; "tiny model";
  s02b03 diagram fades under the bold phrase; s06b01 panel header "Back to the closed box" refers to
  omitted beats; caption space before period ("layer .", "question ."); audio not listened to.
- [x] PUBLISHED 2026-11-11: https://aisafetyrisks.org/works/scaling-monosemanticity-extracting-interpretable-features-from/
  deploy 02c88443-fd1d-43b2-b9e2-f1ed9c9e0f83, video-24048f9cf71b.mp4 (509 s). Live page, media (206 range),
  thumbnail, captions, VideoObject, sitemap, robots, HTTPS redirect verified. Expansion backups deferred.
- Citation recheck 2026-11-11: OpenAlex still has only W7162776923 (2026 upload); Semantic Scholar API
  429 again. Count 37 kept with its stated scope; likely an undercount of citations to the 2024 original.

## Issues and blockers
- Resolved 2026-11-11: the ElevenLabs project key cap was removed and narration finished.
