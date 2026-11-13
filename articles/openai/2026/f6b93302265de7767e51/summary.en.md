---
article_id: f6b93302265de7767e51
source_content_hash: 10adb95fe8f8678ad3029d164ecda87e0d0ce0495562ed7449c2613d3aee965f
source_summary_hash: 6cea2bba71081838d7e940cf1bd896f4454d20eb4646609ce23ead2b0f7365b3
generated_at: '2026-11-13T10:48:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We estimate that we built this in about 1/10th the time it would have
  taken
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: a14791ae49c61b86392027b9cafcb226435162305e2f358a472eb4deafad5c37
---

# Harness engineering: leveraging Codex in an agent-first world

The article recounts a five-month internal product experiment in which Codex wrote all code and supporting engineering artifacts while humans defined goals, designed the environment, and verified results. The team reports a repository of about one million lines and roughly 1,500 merged pull requests, estimating it took about one-tenth the time of hand-writing. Key practices include a short AGENTS.md pointing agents to versioned knowledge bases, exposing interfaces and observability data to agents, and controlling code drift through architectural checks, tests, cross-review, and continuous cleanup.

## Practical use

Offers a concrete reference for building long-lived coding agent environments, especially for knowledge organization, machine-enforceable constraints, observability, and feedback-loop design.

## Evidence and limitations

The efficiency figure is a self-reported estimate from a single internal project, not a controlled comparison. End-to-end autonomy depends on purpose-built tooling and repository structure, and architectural consistency over years of maintenance remains unverified.

[Source](https://openai.com/index/harness-engineering)
