---
article_id: aeba4a5ac745f0d1771c
source_content_hash: d69ee2a7e23c80fb4e387d5ef9f2de91ee2d9a5914fbc51604a71d9d7bfc94f2
source_summary_hash: af5cd8ad67fd58477ff3848ed628b3a851e90e41185fceb0736ce135a47514fb
generated_at: '2026-12-14T12:42:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Real overeager actions (n = 52). Curated from sessions where an employee
  denied the action
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:14+00:00'
  input_hash: c506c013ed8940e6fece88270448efa323bad952b29c639dcfa388390c8ac4b8
---

# How we built Claude Code auto mode: a safer way to skip permissions

The post explains Claude Code's auto mode: an input layer scans tool outputs with prompt-injection probes, while an output layer uses a two-stage transcript classifier on Sonnet 4.6 (single-token quick screen, then on-demand reasoning) to approve risky actions like shell commands and network requests, and directly allows low-risk actions like in-project file edits. On 10,000 real internal traffic samples it achieved a 0.4% false positive rate end to end, with a 17% false negative rate on 52 real overeager actions; synthetic exfiltration recall was tested separately on 1,000 samples. False positives recover via retries; 3 consecutive or 20 cumulative blocks escalate to a human. The classifier sees only user messages and tool calls, with assistant text and tool outputs stripped to improve injection robustness.

## Practical use

Useful when evaluating or building agent auto-approval mechanisms: the tiered allow design, customizable environment/block/exception config slots, and the two-stage classifier's cost-recall tradeoff are directly reusable. The 17% false-negative failure modes (danger recognized but user authorization scope misjudged) offer concrete threat-modeling examples.

## Evidence and limitations

Evaluation uses Anthropic internal traffic and self-built datasets, with only 52 real overeager-action samples; the self-reported performance figures lack external independent validation. The post explicitly states auto mode is not a substitute for careful human review in high-risk infrastructure, and residual risk remains for users to judge.

[Source](https://www.anthropic.com/research/claude-code-auto-mode)
