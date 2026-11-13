# Cloudflare links vulnerability discovery to defense with OpenAI

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-21

The article describes Cloudflare's early-access security service, which uses Daybreak models to investigate customer-authorized code and then ranks risk by combining live traffic, security signals, and validation results, proposing code patches or custom WAF rules. Proposals pass automated checks and team review before customers decide whether to implement them, linking source-code issues to actual exposure in production. A Codex engineering case is also cited for efficiency gains: Cloudflare says four developers rebuilt a product in three days for $1,100 in token costs, while further staffing needs are the owner's estimate.

## Practical use

It shows how code-level vulnerability analysis, production reachability, interim protections, and human approval can be connected into one workflow, useful for designing security operations and AI-assisted development processes.

## Evidence and limitations

The security service is in early access, with no independent detection rates or attack-reduction data provided. The engineering efficiency figure comes from a single customer case and counterfactual estimation; token costs do not represent total project cost, and network-wide blocked traffic cannot be attributed to Daybreak.

[Source](https://openai.com/index/cloudflare-cyber)
