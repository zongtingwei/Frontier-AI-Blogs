---
article_id: 5348a7d239028e9b1bf7
source_content_hash: 2cb3d430529b8f7d3256e443187849040746ffc6f1365b05a9c33947e050b732
source_summary_hash: 590f8939610538888514cfb72ae6039f0f4451e91510510f54cf73ecc5727eab
generated_at: '2027-01-02T14:28:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It builds on Opus 4.7 with improvements across benchmarks, and is a
  more effective collaborator.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:29:36+00:00'
  input_hash: db53ecbca9371d28e90ab6d5085b0ab80d6ae4688d5592b99f8857eed059bdb1
---

# Introducing Claude Opus 4.8

Anthropic has upgraded Claude Opus to version 4.8, with benchmark improvements over Opus 4.7 and unchanged pricing ($5 per million input tokens, $25 per million output tokens). The release also includes dynamic workflows for Claude Code (a research preview that can run hundreds of parallel subagents in a single session and validate outputs), effort-level controls on claude.ai and Cowork (available on all plans, defaulting to high, with extra and max options), and Messages API support for inserting system entries within the messages array. Official evaluations report that Opus 4.8 lets flawed code pass without being flagged at roughly one-quarter the rate of the previous generation.

## Practical use

Helps developers and users understand Opus 4.8's capability changes, pricing, effort-level settings (extra is recommended for hard tasks and long-running asynchronous workflows), which plans support dynamic workflows (Enterprise, Team, Max), and the new way to pass API instructions.

## Evidence and limitations

Benchmark comparisons, early tester feedback, and alignment evaluations are vendor-reported; detailed data requires the Claude Opus 4.8 System Card. Dynamic workflows are in research preview, and Claude Mythos Preview is limited to a small number of institutions for cybersecurity work and not yet generally available.

[Source](https://www.anthropic.com/news/claude-opus-4-8)
