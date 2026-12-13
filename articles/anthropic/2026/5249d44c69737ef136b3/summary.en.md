---
article_id: 5249d44c69737ef136b3
source_content_hash: c5e4cfda7e15933638263a3df0451d0a8723230ab6ab1c1ddd0f681f56a7e60d
source_summary_hash: ec9b02d8907c16cb906ae44743b57f0b8b2eefc5ecc33e390a082214851c3df9
generated_at: '2026-12-13T12:40:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Datadog has an agent write specifications for a deterministic kernel
  to write application code.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:01+00:00'
  input_hash: 54fb80828f306588bd8602dda0f9c8b9e2bd84d631ece11ffdbd81e49c26d68e
---

# How Datadog built a “universal machine tool” for Claude Code

Datadog uses AI coding tools company-wide, with Claude Code producing at least two-thirds of production code for targeted fixes, large refactors, component replacement, and building systems from scratch. As agents wrote more code than humans could review, Datadog went through three projects (Courier, BitsEvolve, Helix) before building Temper: agents write specifications instead of application code, and a deterministic kernel verifies them through four layers — symbolic reasoning, exhaustive state exploration, deterministic simulation with fault injection, and randomized property testing — so the verified artifact matches the running artifact. In the Helix dark factory, Temper serves as both the agent control plane, the tool-building layer, and the Helix control API.

## Practical use

Provides an architectural reference for teams wanting to build high-assurance software with AI agents: extract control logic into explicit hot-reloadable state machine data, keep compilation and verification outside the LLM, and distinguish between a generation bottleneck and a verification bottleneck.

## Evidence and limitations

The content is Datadog's engineering team's self-reported experience and official claims. Helix's productionization is still in progress, and its 2x–5x cost advantage comes from internal shadow-run observations without independent evaluation; Temper's universality is the authors' own view.

[Source](https://claude.com/resources/articles/how-datadog-built-a-universal-machine-tool-for-claude-code)
