# Custom Code Review rules for Codex

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-20

The article describes using AGENTS.md to give Codex Code Review directory-scoped custom rules, converting team knowledge such as compatibility constraints and data boundaries into citable review criteria. OpenAI reports that in the primary suite of evaluations containing known violations and security counterexamples, rule-guided variants recovered 98% of the required custom findings versus a 58.3% baseline. The author recommends writing rules that state constraints to maintain and safe alternatives, and validating them with violations, security cases, and unrelated changes.

## Practical use

Well suited for turning recurring human review comments into a small set of specific repository rules, and clarifying which checks should remain in CI.

## Evidence and limitations

Results come from OpenAI's specific evaluations and do not directly represent accuracy or false-positive rates across all repositories; overly broad rules may add noise, and code review still requires tests, branch protection, and human approval.

[Source](https://developers.openai.com/blog/custom-code-review-rules-for-codex)
