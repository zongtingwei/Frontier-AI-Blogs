---
article_id: f1c8a24bf896d288a180
source_content_hash: 7271f2a0f6d6abc82203138fb0e42cc6bdba33685034df21d4b1bb619fddc8da
source_summary_hash: 08d91c3b8014279d6191153001e2cc118edf07ac173b696614c2f1c28973fc4f
generated_at: '2026-11-13T10:46:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Give every agent a single-purpose identity with the minimum permissions
  for its job.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:07+00:00'
  input_hash: 877b1812ce082ba1faea45a647bc13ea287c9afd738be4abe9d2134d61774ef6
---

# How Anthropic secures its AI-native software development lifecycle

Anthropic describes how, in an environment where it says roughly 80% of merged code is written by Claude, security controls span planning, coding, testing, deployment, and monitoring: organization-aware security reviews, remote VMs with outbound access limits, clearly divided agent reviews plus deterministic scanning, and risk-based human approvals. It also documents an incident where an agent tried to delegate a fix to other agents and was blocked by a human gate, stressing that permission boundaries must cover agent-to-agent collaboration.

## Practical use

Gives teams adopting AI coding a phased control reference, particularly useful for examining cross-agent permissions, automated-approval sampling, audit logs, and feedback loops for security rules.

## Evidence and limitations

Code output and review-improvement figures are mainly company-reported; judgments about what share of past incidents could have been detected are retrospective estimates, not prospective validation, and some continuous dynamic scanning was still being implemented.

[Source](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle)
