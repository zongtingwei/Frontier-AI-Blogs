---
article_id: 23e8ac3f97dad8c18289
source_content_hash: ea9eac04081bffd019bf97e98fb0de5180399b97328031362dcfd317c23a989d
source_summary_hash: bfd2c6411b336ab77e878bf16d97ff1e1c8049dd21bd4d59aefc58211eb528fb
generated_at: '2026-11-13T10:42:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In all four environments, group outcomes were worse when each user
  delegated to their own agent
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 6a7175d3e62e4610d32f52a209d45cc00e0361e01d0ef5be89c262568ad4bc0e
---

# Worse Together: How Performance Breaks Down in Multi-User Multi-Agent Teams

The research built four simulated environments with shared resources and compared a single coordinator against teams of agents each representing a different user, finding that group outcomes were worse for the agent teams in all four environments; three of the environments are released as MAMUBench. Failure modes included slow action, covering others' requests, and unfounded descriptions of other users' wishes. Mitigations were context-dependent: budget tasks benefited from an owner with explicit priorities, while joint ordering benefited more from forcing agents to read pending messages before submitting.

## Practical use

It informs the design of shared budgets, codebases, and order systems, and suggests evaluations should check overall benefit, user authorization, and message-processing order.

## Evidence and limitations

Results come from simulated users and constructed tasks and cannot be directly extended to all real teams. Group scores do not fully account for the cost of modifying others' work without consent, and some behavior judgments were made by models.

[Source](https://alignment.anthropic.com/2026/worse-together)
