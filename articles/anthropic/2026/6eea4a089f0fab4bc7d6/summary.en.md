---
article_id: 6eea4a089f0fab4bc7d6
source_content_hash: 04ce81253a3282937a0a60d71e58fcac33d68906c3d2fbcac614b310e36974c2
source_summary_hash: f054afee4ed022f4e08f7e05d7c94e5ff1a722a45ff63a38b23888eb281412b5
generated_at: '2026-11-13T10:46:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude posts its first evidence-grounded analysis a median of 14 minutes
  after an incident opens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: ffc923f37e4e66adee20c8166c259301d9a9bf8bff09855bd5f882a422c56d65
---

# Claude on call: How Claude Tag serves as Anthropic's first responder for CI/CD failures

The article describes how Anthropic's CI team uses Claude Tag to connect Slack, monitoring tools, and code repositories, combining versioned skills, incident records, and scheduled tasks to triage alerts, investigate in parallel, verify fixes, and produce handoff reports. The team self-reports a median of 14 minutes to first evidence-grounded analysis; a general setup kit provides read-only diagnostics with escalation, actual fixes can become PRs for human review, and a separate agent with engineer permissions manages feature-flag rollouts.

## Practical use

Gives operations teams a reference for distilling troubleshooting playbooks from past incidents, continuously recording experience, and organizing handoffs, while showing different arrangements for diagnostic agents versus execution permissions.

## Evidence and limitations

Data comes from a single internal team, with no sample size or controlled comparison, so general incident-recovery benefits cannot be inferred; the authors acknowledge initial judgments may be wrong and merged fixes still require human approval.

[Source](https://claude.com/resources/articles/ai-ci-cd-on-call)
