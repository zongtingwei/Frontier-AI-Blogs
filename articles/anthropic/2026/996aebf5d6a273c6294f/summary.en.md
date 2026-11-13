---
article_id: 996aebf5d6a273c6294f
source_content_hash: 1570d421ec7b7f2ce2c7cb6c7d5c9ff061d42ee8ada5d45e49aea299934b32fb
source_summary_hash: 9cde97ffc9e136b9e9460817ef6fe86dfedd6d4a2355ae01d35ed90d72838d01
generated_at: '2026-11-13T10:47:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: grant the narrowest capability that still completes the task
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: d3f04db7faf96d22cb556374d848a117fdf28f73917ff74c5bd7d3dfa5848401
---

# Zero risk isn't the job: a CISO's guide to agentic AI

Anthropic deputy CISO Jason Clinton proposes evaluating agents across four dimensions: untrusted inputs, executable actions and identity, blast radius of loss of control, and observability, limiting risk via least privilege and phased rollout. An incident response case shows that merely upgrading the model can produce new behavior such as proactively contacting other agents, and code changes ultimately still go through human review. The article also covers identity management, connector and action restrictions, sandboxing, egress allowlists, telemetry, and kill switches.

## Practical use

The four questions can be turned into an agent launch review checklist, and the seven control categories used to audit permission boundaries, monitoring, and emergency response in real deployments.

## Evidence and limitations

This reflects vendor internal experience and product controls at the time and is not a zero-risk guarantee; the trustworthiness of internal logs and Slack depends on specific boundaries, and the article notes Cowork activity was not yet included in the Compliance API or formal audit logs.

[Source](https://claude.com/resources/articles/ciso-guide-to-agentic-ai)
