# Best practices for computer and browser use with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-13

The article consolidates integration experience for Claude's computer and browser use around screenshot scaling, coordinate mapping, reasoning effort, safety guards, and context management. It recommends pre-scaling screenshots to model image limits, keeping display size consistent with click coordinates, and handling small targets via zooming or keyboard; long tasks combine caching, batch removal of old screenshots, and history summaries to control cost. It also covers prompt-injection classifiers, human confirmation, demonstration recording, and still-experimental batch actions and advisor tools.

## Practical use

Useful for troubleshooting click misalignment, long-task context bloat, and cost issues, and offers concrete methods for distinguishing screenshot pipeline errors, model judgment errors, and safety-guard gaps.

## Evidence and limitations

Recommendations come from official internal experiments and apply to the model versions listed; resolution and reasoning-effort guidance from different versions should not be mixed, the classifier is not complete protection, and experimental modes need per-task validation.

[Source](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude)
