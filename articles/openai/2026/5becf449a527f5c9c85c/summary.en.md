---
article_id: 5becf449a527f5c9c85c
source_content_hash: 851cfc1fa28c96b697d86f8417a59d13c48ae83afb487db67a323ccc365345eb
source_summary_hash: 9c7dd1059d3f6f5daff3c559fb25ccbfae2a238b601261ac23fc925f0fbbac81
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it analyzes your repository to understand the security-relevant structure
  of the system
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 76569b6af661a4da29eabbdc17e4d6a378d1bd9e52b89e1c0e0a60a6536cdf76
---

# Codex Security: now in research preview

Codex Security, renamed from Aardvark, launched a research preview at the time of writing. It analyzes a repository to build an editable threat model, then hunts for vulnerabilities ranked by system risk, verifies them in sandboxes where possible, and proposes patches consistent with project behavior. The vendor reports that over the prior 30 days it scanned more than 1.2 million commits across test customers' external repositories, identifying 792 critical and 10,561 high-severity findings, while using feedback and verification to reduce false positives and severity overstatement.

## Practical use

Helps security teams understand connecting threat modeling, executable verification, and fix suggestions, and how project context and risk feedback make reports more actionable.

## Evidence and limitations

Scan volumes and quality improvements are official test data; finding counts don't equal independently confirmed unique vulnerabilities, and no recall rate is given. Verification depends on project environments and doesn't cover all issues; preview eligibility and free-period terms only applied to the announcement.

[Source](https://openai.com/index/codex-security-now-in-research-preview)
