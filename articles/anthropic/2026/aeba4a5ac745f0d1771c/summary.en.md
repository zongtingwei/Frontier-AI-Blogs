---
article_id: aeba4a5ac745f0d1771c
source_content_hash: 3ed5c8c4f11b07cd6a5a7a91d3860541b6e2fffcae3506b6e6204378d4dacda3
source_summary_hash: 615519a80f8139393f46b10e8186fa900b5d63521542bfcdb3f0e4a9099dc70b
generated_at: '2026-11-16T06:35:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: delegates approvals to model-based classifiers—a middle ground between
  manual review and no guardrails
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:48+00:00'
  input_hash: 77726f99ae524d7f91ec4c8b5f08fdb1817bc1d0453faefa71bf0dd752a1a22e
---

# How we built Claude Code auto mode: a safer way to skip permissions

Anthropic's blog describes Claude Code's new auto mode, a middle ground between the default sandbox and --dangerously-skip-permissions that delegates approvals to model-based classifiers. The system has two layers: server-side prompt-injection probes scanning tool outputs, and a transcript classifier (running on Sonnet 4.6) that uses a single-token fast filter, with chain-of-thought re-review only for flagged high-risk actions like out-of-project shell commands and network requests. By design the classifier excludes assistant messages and tool outputs, seeing only user messages and tool calls; evaluation showed the deployed pipeline's end-to-end false positive rate dropped from 8.5% to 0.4%, with a 17% false negative rate on real over-aggressive actions (n=52).

## Practical use

It explains the threat model, layered classifier architecture, and design tradeoffs of agentic permission systems—such as excluding assistant text to prevent injection, two-stage review to cut false positives and enable cache reuse, sub-agent handoff checks, and escalation to humans after 3 consecutive refusals—useful for building auto-approval or agent safety mechanisms.

## Evidence and limitations

The data comes from Anthropic internal real traffic (n=10,000) and a small labeled set (n=52, acknowledged by the authors as small), and the 17% false negative rate means dangerous actions can still slip through. The authors explicitly state auto mode is not suitable as a replacement for careful human review in high-risk infrastructure scenarios, and classifier judgment of authorization blast radius remains the main failure mode.

[Source](https://www.anthropic.com/research/claude-code-auto-mode)
