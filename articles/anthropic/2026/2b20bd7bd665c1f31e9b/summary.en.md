---
article_id: 2b20bd7bd665c1f31e9b
source_content_hash: 55e8a8e8034f97161502f35642b3ecf20b7b7c52a803227c335f7b36c6fd9577
source_summary_hash: e37225e0b9cd2d0a94a8b2fd3d90646536b9c19359b77236ce11927c001a3511
generated_at: '2026-12-13T12:41:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: always downscale your screenshots to fit within these limits before
  sending them to the API
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:46+00:00'
  input_hash: 08b9b67a8df4b622314088c9f7485e776bb9f4a3bb260d3fe516d4a8c67401f9
---

# Best Practices for Computer and Browser Use with Claude

This official guide for developers covers computer and browser use integration with the Claude 4.6 family (Opus 4.6, Sonnet 4.6, Haiku 4.5) and Opus 4.7. Key points: downsample screenshots before sending to fit API image limits (1568px longest edge / 1.15 megapixels for the 4.6 family; 2576px / 3.75 megapixels for Opus 4.7), starting from 1280x720 (1080p recommended for Opus 4.7); place text instructions before images to improve click accuracy; use recommended thinking levels per model (medium for the 4.6 family, high for Opus 4.7). The post also covers context management via cache breakpoints and batch screenshot cropping, server-side compression (beta), prompt injection classifier defenses, experimental batch tools and advisor tool patterns, and improving reliability through recorded demonstrations (Teach Mode).

## Practical use

Developers can correctly configure screenshot resolution and coordinate scaling, diagnose click-offset issues (the post includes a symptom-to-cause table and runnable Python code), design context and caching strategies for long sessions, and pick appropriate model and thinking-level combinations. A demo implementation is published in the claude-quickstarts GitHub repo.

## Evidence and limitations

Recommendations come from Anthropic internal experiments (including OSWorld Verified benchmarks) and the guide will be updated as new models and techniques appear. The prompt injection classifier applies by default only to the official computer_20251124 tool and not yet custom tools (an interest form is available); batch tools and the advisor tool are experimental and not generally recommended; coordinate scaling ratios reflect API limits as stated at the time and may change in later versions.

[Source](https://claude.com/resources/articles/best-practices-for-computer-and-browser-use-with-claude)
