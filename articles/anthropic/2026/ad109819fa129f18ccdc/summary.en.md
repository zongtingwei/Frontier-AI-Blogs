---
article_id: ad109819fa129f18ccdc
source_content_hash: e1b9423e54906b29bbb7b44e09df0ae2e2c64b834ccdc10013dac2cf3c8c2592
source_summary_hash: 7c3d944d9a5f1954f4b6821734ccf405fe8b911a4fce424779d3246c08331012
generated_at: '2026-11-13T10:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Auto mode may have a small impact on token consumption, cost, and latency
  for tool calls.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: 33cb3f647d134af894b9133fe430c5ce29e74e014920719205d12b47bcc21af8
---

# Auto mode for Claude Code

The article introduces Claude Code auto mode, where a classifier checks potential destructiveness, sensitive-data exfiltration, or malicious code execution risk, allowing operations judged safe to continue automatically and guiding the model toward alternative paths after blocking a risky action. When blocks keep triggering, the system eventually requests user approval. The body records a research preview for Team plans with plans for wider availability, while a July 10, 2026 header update notes it is now generally available to all users.

## Practical use

Helps developers and admins understand the purpose of this permission mode, how to enable and disable it, and the invocation cost and latency trade-offs when reducing approval interruptions.

## Evidence and limitations

The body and header update reflect different release stages; the classifier may miss dangerous actions or block benign ones, the article still recommends isolated environments, and no quantitative safety evaluation is given.

[Source](https://claude.com/resources/articles/auto-mode)
