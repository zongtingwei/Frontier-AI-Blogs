# An update on recent Claude Code quality reports

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-23

Anthropic's postmortem on user reports that Claude Code responses had degraded confirms three independent changes: a March 4 drop of default reasoning effort from high to medium (reverted April 7), a March 26 caching bug that cleared history thinking each turn via misuse of the clear_thinking_20251015 header (fixed April 10 in v2.1.101), and an April 16 system prompt word-count limit that hurt code quality (reverted April 20). All three issues were resolved by April 20 (v2.1.116), the API was unaffected, and Anthropic reset all subscribers' usage limits on April 23. The company also outlined follow-up improvements, including expanded internal real-build usage, stronger system prompt evaluation and audits, and gradual rollouts.

## Practical use

Provides technical details on three concrete defects—the reasoning-effort default tradeoff, memory loss from the clear_thinking_20251015 header misuse, and a system prompt single-line instruction causing roughly a 3% benchmark drop—plus Anthropic's remediation measures, useful as a reference for product engineering decisions and rollback management.

## Evidence and limitations

This is an official retrospective based on Anthropic's own investigation and internal ablation evaluations (e.g., the 3% figure), with no independent third-party verification. The fixes and improvements described at the time of writing have not been independently confirmed as executed.

[Source](https://www.anthropic.com/research/april-23-postmortem)
