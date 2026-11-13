---
article_id: 2b20bd7bd665c1f31e9b
source_content_hash: e7b23ac2e049ef65ee3a625eb969bc6a4ab95c31418df44f9f130cdf7cb1a7cc
source_summary_hash: 8d6271c36409e1073c3abb8abebc120ddd73c5a0a1a3ff48fca5e5ec6ecae6bb
generated_at: '2026-11-13T10:48:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: always downscale your screenshots to fit within these limits before
  sending them to the API.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 4be36d47afa99481e155d3ace2366416c2dd8a3889399a01922565ce972b1d69
---

# Best practices for computer and browser use with Claude

The article consolidates integration experience for Claude's computer and browser use around screenshot scaling, coordinate mapping, reasoning effort, safety guards, and context management. It recommends pre-scaling screenshots to model image limits, keeping display size consistent with click coordinates, and handling small targets via zooming or keyboard; long tasks combine caching, batch removal of old screenshots, and history summaries to control cost. It also covers prompt-injection classifiers, human confirmation, demonstration recording, and still-experimental batch actions and advisor tools.

## Practical use

Useful for troubleshooting click misalignment, long-task context bloat, and cost issues, and offers concrete methods for distinguishing screenshot pipeline errors, model judgment errors, and safety-guard gaps.

## Evidence and limitations

Recommendations come from official internal experiments and apply to the model versions listed; resolution and reasoning-effort guidance from different versions should not be mixed, the classifier is not complete protection, and experimental modes need per-task validation.

[Source](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude)
