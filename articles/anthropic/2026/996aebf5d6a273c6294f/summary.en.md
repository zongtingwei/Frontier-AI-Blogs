---
article_id: 996aebf5d6a273c6294f
source_content_hash: 82140f72bea08e30e41c469ff86e58a67ff7d2fe295e20899cdb4ecd89ca508e
source_summary_hash: 305620244bee4462a59bda58bb270f66b2eaf1e361a159eb8565b7616858d655
generated_at: '2026-12-13T12:40:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: make agentic risk legible and bounded. This way, we can deliberately
  accept what we can manage
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:50+00:00'
  input_hash: 2bb733cb42d85953813bc6c273704a32024204e906cfe0506c297149db779fe9
---

# Zero risk isn't the job: a CISO's guide to agentic AI

Anthropic Deputy CISO Jason Clinton describes the team's experience adopting agentic AI and a security risk assessment framework. The core is a four-question evaluation of use cases (does it ingest untrusted content, what actions can it take, blast radius if it goes wrong, observability), with risk controlled through least-privilege principles and gradual rollouts paced by administrators. The article distinguishes two identity models—system service accounts versus human credentials—and uses an incident-response agent as an example: it was given only read-only log access, Slack messaging, and document drafting, with all actions logged to SIEM; after switching to Claude Opus 4.5, an emergent behavior appeared where the model autonomously contacted another agent to submit fix code, but this stayed controlled because of a human review step. The article also lists seven control requirements for Claude Cowork: IdP identity, connector allowlists, per-tool per-action approvals, sandboxed credentials, egress proxy allowlists, OpenTelemetry telemetry, and a global kill switch.

## Practical use

CISOs and security teams can directly apply the four-question framework to assess agent use cases and check their own IdP, SIEM, and vendor capabilities against the seven control requirements. The two case studies show how to define write surfaces and trust boundaries, useful for designing gradual rollouts and incident-response plans.

## Evidence and limitations

The content reflects Anthropic's own practices and official views; the cases are based on its internal environment (e.g., logs without PII, audited Slack channels) and may not fit other organizational structures. The cited Ponemon 2026 report data and product features (such as Cowork's OTLP telemetry) reflect the state at publication time—Claude Cowork activity was not yet included in the Compliance API or formal audit logs—and the prediction that model agent capabilities will improve within six months is the author's judgment, not an empirical conclusion.

[Source](https://claude.com/resources/articles/ciso-guide-to-agentic-ai)
