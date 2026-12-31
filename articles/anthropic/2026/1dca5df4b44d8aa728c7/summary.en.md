---
article_id: 1dca5df4b44d8aa728c7
source_content_hash: dfd94b67387d828a526cbbc3970fb8a0bf1ca567bd8ce77a7a73c3b75eb2ecd7
source_summary_hash: fa8d3b0957dd497539c6861722aa9f807dcb4d8bf6463399ae51d72c944e825c
generated_at: '2026-12-31T05:26:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: security and technical leaders can understand and bound risk as they
  scale Claude Code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:54+00:00'
  input_hash: 7f1473059be4ec0716d9628b6e73626311933d27e59ed5433e7c0c2c744bd52e
---

# The enterprise guide to securing coding agents

This guide for Team and Enterprise plan administrators covers how to assess and constrain coding agent risks. It provides six questions for evaluating vendors, four agent-specific risks (credential leakage, unreviewed dependencies, data exfiltration, prompt injection), plus defenses in a judgment layer (alignment training, prompt-injection probes, auto mode classifier) and a fixed-boundary layer (permission rules, Bash command parsing, hooks, sandboxes and egress allowlists). It also explains centrally locking down policies via managed settings and rolling out starting from a single-repository pilot.

## Practical use

Helps security and technical leaders evaluate coding agent vendors against a checklist, configure permission rules, sandboxes, hooks and centralized managed settings by risk type, and set human approval flows for high-risk operations listed in the guide (such as production database migrations and IAM changes).

## Evidence and limitations

Some features described (such as Enterprise Frontier Safeguards and skill/plugin scanning) are in staged rollout per the blog; Salesforce's efficiency and incident figures are company-reported, and Salesforce Ventures is an Anthropic investor. Model refusal rates and auto mode interception rates come from official tests and controlled research rather than production measurements, and cloud sessions are unavailable to organizations with zero data retention, HIPAA configurations or customer-managed keys.

[Source](https://claude.com/resources/articles/enterprise-guide-to-securing-coding-agents)
