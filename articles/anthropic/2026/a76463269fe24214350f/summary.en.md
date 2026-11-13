---
article_id: a76463269fe24214350f
source_content_hash: 57ca825361a3b86df4b90fd25191fc6b770efa2be67ed3eefdc553fba4606833
source_summary_hash: 538ec20e8e87849cda9c1a3ffe805ab584de66fafbf8765ba9ed3bc1d5513242
generated_at: '2026-11-13T10:48:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each became an interface that made few assumptions about the others,
  and each could fail or be replaced independently.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: be1281899bfeef889bc57e8a145811a47ec58681de527207cb3b2fca69ba69b3
---

# Scaling Managed Agents: Decoupling the brain from the hands

The article explains how Managed Agents split the model and its runtime framework, execution sandbox, and persistent session logs into independent components, allowing the sandbox and framework to recover separately and keeping credentials isolated from environments that generated code can access. Session logs are stored outside the context window and can be re-read in event fragments, and on-demand sandbox startup reduces waiting: Anthropic reports median first-token latency dropped about 60% and p95 dropped over 90%, while supporting multiple frameworks and execution environments.

## Practical use

Offers an architectural reference for fault recovery, credential isolation, resumable context, and on-demand resource scheduling in long-running agents.

## Evidence and limitations

The latency improvements are the vendor's internal architectural results without full workload, sample, or measurement conditions. Persistent logs guarantee re-readability but do not mean the model will automatically pick the right context or that tasks will succeed.

[Source](https://www.anthropic.com/research/managed-agents)
