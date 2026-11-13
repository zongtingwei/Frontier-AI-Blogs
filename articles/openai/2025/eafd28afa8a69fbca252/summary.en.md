---
article_id: eafd28afa8a69fbca252
source_content_hash: aa4ac8ada305a960e0c1176a20d8677463cbc9b7b07b6fdf1cb67c6a338c7417
source_summary_hash: 76c626ffe1e1646f97e4bbf100fee973434291203e6ade71cf84957b429a3fdd
generated_at: '2026-11-13T10:49:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Humans made the structural decisions and set the invariants; Codex
  then filled in large amounts of code
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:50+00:00'
  input_hash: 9b598ca39edf52566524a8418ccf56200723d0d57e132ba013575f6c712420d7
---

# How we used Codex to build Sora for Android in 28 days

The article recounts how four engineers took the Sora Android app from prototype to public release in 28 days using early GPT-5.1-Codex; the team reports consuming roughly 5 billion tokens and estimates 85% of the code was written by Codex. Engineers first fixed the architecture and implemented exemplar features, then had Codex understand existing code, plan, and execute step by step, using the iOS and backend implementations as cross-platform reference. Parallel sessions sped up coding but made decisions, review, and integration the bottleneck, with architecture judgment and real-experience testing kept with humans.

## Practical use

Provides a concrete AI-assisted development workflow: establish architecture and exemplars first, store constraints in AGENTS.md, make implementation plans reviewable, and limit parallel tasks by human feedback and integration capacity.

## Evidence and limitations

The timeline, code share, and 99.9% crash-free rate are team-reported with no controlled comparison, and the project started from an existing iOS app and backend, so gains cannot be extrapolated to other teams. The article notes the Sora product has been unavailable since April 26, 2026, so shipping and tool availability descriptions should be read in historical context.

[Source](https://openai.com/index/shipping-sora-for-android-with-codex)
