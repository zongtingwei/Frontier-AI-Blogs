# Update on Claude Models' Ability to Find and Exploit Vulnerabilities in Simulated Cyber Ranges

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-16

Anthropic, partnering with Incalmo, evaluated Claude's offensive cyber capabilities on simulated cyber ranges of 25-50 hosts. Claude Sonnet 4.5 completed an Equifax breach scenario simulation in 2 of 5 trials using only publicly available tools like Bash on Kali Linux: it directly identified the publicly known CVE-2017-5638 and wrote exploit code without the custom cyber toolkits earlier models relied on, whereas Claude Sonnet 3.5 failed in all 5 trials without the toolkit. The blog also notes Sonnet 4.5 was not consistently successful—5 of 9 networks still required the custom toolkit to make progress.

## Practical use

Shows the current capability boundaries and evolution of frontier AI models in more realistic multi-stage attack scenarios, useful for security teams assessing the urgency of patch management and vulnerability remediation; full evaluation records are publicly available on the Incalmo site and in Section 5.3 of the Claude Sonnet 4.5 system card.

## Evidence and limitations

All results come from simulated ranges with synthetic PII data and do not reflect real-world performance; sample sizes are small (2 of 5 trials on the Equifax scenario); the evaluation was conducted by Anthropic and Incalmo as vendor-reported results, and the blog cautions against overstating current model capabilities.

[Source](https://www.anthropic.com/research/cyber-toolkits-update)
