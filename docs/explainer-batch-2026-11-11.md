# Explainer batch — 11 November 2026

Six priority papers were selected from the research shortlist for coverage of human feedback,
inner alignment, adversarial control, persistent backdoors, feature interpretability and broad
misalignment after narrow fine-tuning. Three production agents handled two papers each.
The lead reviewed all six scripts and verified the completed videos' captions and sample frames,
short cuts, thumbnails, later-research evidence, citation records and publication checks.

## Published outputs

For each work, the full video, thumbnail and captions are under `out/`; the portrait short,
cover and captions are under `out/short/`. `short-package.yaml` and `youtube.yaml` hold
draft social packaging. Shorts remain local; no YouTube or Instagram posting was performed.
All listed remaining review issues are minor, including limitations of audio verification.
The reports enumerate every issue by location and severity, including scenes with visual
issues. No caption shape failures remain.

### RLHF

- [Live explainer](https://aisafetyrisks.org/works/deep-reinforcement-learning-from-human-preferences/)
- [All remaining review issues](../automations/works/deep-reinforcement-learning-from-human-preferences/checks/report.md)
- [Production handover](../automations/works/deep-reinforcement-learning-from-human-preferences/HANDOVER.md)
- [Full video](../automations/works/deep-reinforcement-learning-from-human-preferences/out/video.mp4)
- [Portrait short](../automations/works/deep-reinforcement-learning-from-human-preferences/out/short/video.mp4)
- [Short package](../automations/works/deep-reinforcement-learning-from-human-preferences/short-package.yaml)

### Learned Optimization

- [Live explainer](https://aisafetyrisks.org/works/risks-from-learned-optimization-in-advanced-machine-learning/)
- [All remaining review issues](../automations/works/risks-from-learned-optimization-in-advanced-machine-learning/checks/report.md)
- [Production handover](../automations/works/risks-from-learned-optimization-in-advanced-machine-learning/HANDOVER.md)
- [Full video](../automations/works/risks-from-learned-optimization-in-advanced-machine-learning/out/video.mp4)
- [Portrait short](../automations/works/risks-from-learned-optimization-in-advanced-machine-learning/out/short/video.mp4)
- [Short package](../automations/works/risks-from-learned-optimization-in-advanced-machine-learning/short-package.yaml)

### Emergent Misalignment

- [Live explainer](https://aisafetyrisks.org/works/emergent-misalignment-narrow-finetuning-can-produce-broadly/)
- [All remaining review issues](../automations/works/emergent-misalignment-narrow-finetuning-can-produce-broadly/checks/report.md)
- [Production handover](../automations/works/emergent-misalignment-narrow-finetuning-can-produce-broadly/HANDOVER.md)
- [Full video](../automations/works/emergent-misalignment-narrow-finetuning-can-produce-broadly/out/video.mp4)
- [Portrait short](../automations/works/emergent-misalignment-narrow-finetuning-can-produce-broadly/out/short/video.mp4)
- [Short package](../automations/works/emergent-misalignment-narrow-finetuning-can-produce-broadly/short-package.yaml)

### AI Control

- [Live explainer](https://aisafetyrisks.org/works/ai-control-improving-safety-despite-intentional-subversion/)
- [All remaining review issues](../automations/works/ai-control-improving-safety-despite-intentional-subversion/checks/report.md)
- [Production handover](../automations/works/ai-control-improving-safety-despite-intentional-subversion/HANDOVER.md)
- [Full video](../automations/works/ai-control-improving-safety-despite-intentional-subversion/out/video.mp4)
- [Portrait short](../automations/works/ai-control-improving-safety-despite-intentional-subversion/out/short/video.mp4)
- [Short package](../automations/works/ai-control-improving-safety-despite-intentional-subversion/short-package.yaml)

## Pending narration

Sleeper Agents and Scaling Monosemanticity have source-verified notes and independently
science-reviewed storyboards. ElevenLabs returned HTTP 401 quota_exceeded: the project key
had 22 of 25,000 credits remaining. Sleeper has no cached narration clips; Monosemanticity
has seven. The account has existing credits, but changing the key cap was presented for
confirmation under the browser tool's account-settings rules. No approval was received,
and no key, limit or account configuration was changed. Resume `paper-video narrate <slug>`
after the cap is raised or refreshed, retaining cached clips; then complete scenes, assembly,
page review, short review, approval and deployment. Their files remain local.

- `automations/works/sleeper-agents-training-deceptive-llms-that-persist-through/HANDOVER.md`
- `automations/works/scaling-monosemanticity-extracting-interpretable-features-from/HANDOVER.md`

## Verification and deferred work

Both suites pass (3 site tests, 46 automation tests), and production builds pass. Live checks
cover page/canonical, current hashed video, byte ranges, thumbnail/captions, VideoObject and
chapter links, sitemap, robots and HTTPS redirects. Deployment IDs are in [deployment.md](deployment.md).
Reviews used source claims, captions, frame inspection and audio timing/silence checks;
listening verification was unavailable.

The lead extended the default review budget for focused corrections found in Emergent
Misalignment's second page/short review and AI Control's second short review, within the
user's request to finish autonomously. Every resulting artifact required a fresh independent
review; no failed quality gate was waived.

Expansion backups are deferred because the drive is unmounted. Local exports and narration
are retained, and the pipeline records full/short backup entries in
[media-backups.md](../automations/backlog/media-backups.md).

Search Console reports the submitted sitemap as Success. Its older video-indexing report
shows seven existing videos excluded as “Video isn't on a watch page”; further investigation
is needed. These reports predate the new batch and do not establish new-page indexing.
