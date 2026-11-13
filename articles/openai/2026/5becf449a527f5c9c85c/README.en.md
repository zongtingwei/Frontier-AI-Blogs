# Codex Security: now in research preview

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

Codex Security, renamed from Aardvark, launched a research preview at the time of writing. It analyzes a repository to build an editable threat model, then hunts for vulnerabilities ranked by system risk, verifies them in sandboxes where possible, and proposes patches consistent with project behavior. The vendor reports that over the prior 30 days it scanned more than 1.2 million commits across test customers' external repositories, identifying 792 critical and 10,561 high-severity findings, while using feedback and verification to reduce false positives and severity overstatement.

## Practical use

Helps security teams understand connecting threat modeling, executable verification, and fix suggestions, and how project context and risk feedback make reports more actionable.

## Evidence and limitations

Scan volumes and quality improvements are official test data; finding counts don't equal independently confirmed unique vulnerabilities, and no recall rate is given. Verification depends on project environments and doesn't cover all issues; preview eligibility and free-period terms only applied to the announcement.

[Source](https://openai.com/index/codex-security-now-in-research-preview)
