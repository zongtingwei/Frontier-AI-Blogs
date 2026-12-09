# Unhobbling agent harnesses

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

The blog argues that agent harness engineering requires balancing added structure against over-constraining the model, and lists seven anti-patterns: ritual verification instructions, per-call intermediate reviews, forcing written reasoning, fixed workflow rules, overly narrow tools, forced subagent delegation, and hiding or distorting time/token resource signals. A toy customer-support benchmark quantifies the impact: reviewing every tool call raises per-ticket cost roughly 89% with no accuracy gain, forced verification agents raise cost about 55%, and a 6,000-token budget leaves only 41% of the last five tickets per shift solved (versus 100% at 40,000 tokens). The authors provide harness-audit and prompt-audit commands (in the claude-api skill); auditing eight self-planted anti-patterns cut per-ticket cost by about 23% on average.

## Practical use

Readers can use it to audit and strip harness structures that no longer help newer models: control effort via the effort parameter, offer general tools (shell/SQL), show real time and token limits, avoid emphasis words like IMPORTANT/MUST and forced subagent roles, and run prompt-audit and harness-audit on prompts and harness code, comparing scores and costs with evals before and after changes.

## Evidence and limitations

The cost and resolution figures come from the company's own toy support-desk benchmark, and the anti-patterns in the audit experiment were deliberately planted by the vendor as examples. The guidance is based on specific Claude versions (e.g., Opus 5.5, Fable 5.2) and may not apply to other models or all harnesses; the vendor recommends validating with your own evals.

[Source](https://claude.dev/blog/unhobbling-agent-harnesses)
