# How we built Claude Code auto mode: a safer way to skip permissions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-25

The post explains Claude Code's auto mode: an input layer scans tool outputs with prompt-injection probes, while an output layer uses a two-stage transcript classifier on Sonnet 4.6 (single-token quick screen, then on-demand reasoning) to approve risky actions like shell commands and network requests, and directly allows low-risk actions like in-project file edits. On 10,000 real internal traffic samples it achieved a 0.4% false positive rate end to end, with a 17% false negative rate on 52 real overeager actions; synthetic exfiltration recall was tested separately on 1,000 samples. False positives recover via retries; 3 consecutive or 20 cumulative blocks escalate to a human. The classifier sees only user messages and tool calls, with assistant text and tool outputs stripped to improve injection robustness.

## Practical use

Useful when evaluating or building agent auto-approval mechanisms: the tiered allow design, customizable environment/block/exception config slots, and the two-stage classifier's cost-recall tradeoff are directly reusable. The 17% false-negative failure modes (danger recognized but user authorization scope misjudged) offer concrete threat-modeling examples.

## Evidence and limitations

Evaluation uses Anthropic internal traffic and self-built datasets, with only 52 real overeager-action samples; the self-reported performance figures lack external independent validation. The post explicitly states auto mode is not a substitute for careful human review in high-risk infrastructure, and residual risk remains for users to judge.

[Source](https://www.anthropic.com/research/claude-code-auto-mode)
