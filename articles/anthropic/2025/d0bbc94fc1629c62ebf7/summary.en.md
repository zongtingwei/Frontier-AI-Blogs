---
article_id: d0bbc94fc1629c62ebf7
source_content_hash: 524a57997face438fdc86dbf6f38b0801300faeee79f8aabef60d78e9cc000a9
source_summary_hash: b2d897f06fd63ef269861b226c148e9bf9a53b359f2d84d7034fb10b7b36a0c4
generated_at: '2026-11-13T10:49:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: combining the memory tool with context editing improved performance
  by 39% over baseline.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 1a01a7f98770a24a9134b114c370ba43757610a3bd0331f9d5c2f0ecd3dca7d2
---

# Managing context on the Claude Developer Platform

The article introduces context editing and the memory tool, then in public beta: the former clears stale tool calls and results as token limits approach, while the latter persists cross-session information via files on developer infrastructure. Both, combined with Claude Sonnet 4.5's context awareness, help retain project state, research findings, and intermediate results. On an internal agent search benchmark, the vendor reports 39% performance improvement when used together and 29% with context editing alone; a 100-turn web search evaluation showed 84% token savings.

## Practical use

Helps developers distinguish in-window cleanup from out-of-window persistence and design state retention, result eviction, and client-side storage responsibilities for long tasks.

## Evidence and limitations

The improvement figures come from vendor-specific benchmarks without details on metric definitions, sample size, or baseline configuration; they cannot be generalized to all long tasks and do not guarantee information is never lost.

[Source](https://claude.com/resources/articles/context-management)
