# Best Practices for Computer and Browser Use with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-13

This official guide for developers covers computer and browser use integration with the Claude 4.6 family (Opus 4.6, Sonnet 4.6, Haiku 4.5) and Opus 4.7. Key points: downsample screenshots before sending to fit API image limits (1568px longest edge / 1.15 megapixels for the 4.6 family; 2576px / 3.75 megapixels for Opus 4.7), starting from 1280x720 (1080p recommended for Opus 4.7); place text instructions before images to improve click accuracy; use recommended thinking levels per model (medium for the 4.6 family, high for Opus 4.7). The post also covers context management via cache breakpoints and batch screenshot cropping, server-side compression (beta), prompt injection classifier defenses, experimental batch tools and advisor tool patterns, and improving reliability through recorded demonstrations (Teach Mode).

## Practical use

Developers can correctly configure screenshot resolution and coordinate scaling, diagnose click-offset issues (the post includes a symptom-to-cause table and runnable Python code), design context and caching strategies for long sessions, and pick appropriate model and thinking-level combinations. A demo implementation is published in the claude-quickstarts GitHub repo.

## Evidence and limitations

Recommendations come from Anthropic internal experiments (including OSWorld Verified benchmarks) and the guide will be updated as new models and techniques appear. The prompt injection classifier applies by default only to the official computer_20251124 tool and not yet custom tools (an interest form is available); batch tools and the advisor tool are experimental and not generally recommended; coordinate scaling ratios reflect API limits as stated at the time and may change in later versions.

[Source](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude)
