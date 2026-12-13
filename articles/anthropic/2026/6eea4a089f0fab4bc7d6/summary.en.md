---
article_id: 6eea4a089f0fab4bc7d6
source_content_hash: 35c12c1d381a0f5056b997342e23cf2861d47263440f43ba176826fddb3fd41b
source_summary_hash: fde3bd3c748cbace0565a8e8f3f9a18e45b8d81ff40120a116cedaed52505a2a
generated_at: '2026-12-13T12:40:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: typically publishing its first analysis within 15 minutes.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:45+00:00'
  input_hash: 83027b4d3c75aec1daa1a8a9bf71b7299234dc47584f1b238c62f5dbb72aee0e
---

# Claude on call: How Claude Tag serves as Anthropic's first responder for CI/CD failures

Anthropic's CI team engineers built an on-call agent using Claude Tag, combining a Slack channel, MCP connectors (Grafana, PagerDuty, GitHub, Kubernetes, etc.), and markdown skill files to detect, triage, fix, and hand off CI/CD failures. The company reports Claude typically publishes a first situation report within 15 minutes, gives its first evidence-based analysis a median of 14 minutes after an incident opens, and has identified root causes as fast as 4 minutes. The system logs lessons in a lessons.md file to form a self-improvement loop, and an oncall-kit is available for teams to reuse.

## Practical use

Shows how to build a CI/CD on-call agent with Claude Tag, MCP connectors, and skill files, covering detection, triage, repair, verification, and handoff. The GitHub oncall-kit can turn a team's incident history into triage playbooks, useful for engineering teams implementing their own AI on-call process.

## Evidence and limitations

Metrics (such as first analysis within 15 minutes and 8x code volume) are Anthropic's internal self-reported figures and are not independently verified; results depend on its internal toolchain and permission setup, so other teams must adapt accordingly. The blog itself notes the report format needed multiple iterations to reach readable standards.

[Source](https://claude.com/resources/articles/ai-ci-cd-on-call)
