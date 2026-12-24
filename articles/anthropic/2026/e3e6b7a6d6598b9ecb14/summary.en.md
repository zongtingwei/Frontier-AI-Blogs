---
article_id: e3e6b7a6d6598b9ecb14
source_content_hash: 395f8ffe494d894204d0e3dffaccf1b50db03e480edad96ea22a1ce900988837
source_summary_hash: 4b7b6b0a6ecbc77a48d7f1875bd52180318ff5ce77bfa37c1cbdda2bcac9e9be
generated_at: '2026-12-24T02:05:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 594 projects have enrolled, and their maintainers have patched 21,337
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-24T02:06:35+00:00'
  input_hash: c954ece270fc4d45d6547278d8b535a50f3cdc99b0f5ce6c5d13f766c10b1917
---

# OSS Scanner: Early results and updates

Anthropic's blog presents early data from OSS Scanner, its opt-in open source vulnerability scanning tool. 594 projects enrolled, and as of December 15, 2026 the tool sent 85,077 reports; maintainers patched 25% of findings (36% for high/critical severity), with median fix times of 6.6 days (4.7 days for critical). External expert review found 99% of high/critical findings met coordinated vulnerability disclosure criteria and 78% agreement on severity ratings; 84% of reports included at least one Claude-reviewed patch, with unmodified merged Claude patches showing only a 0.2% rollback rate within 14 days. Estimated total API cost was $8.7 million, roughly $79 per report.

## Practical use

Provides real-world performance data on automated vulnerability discovery, severity rating, and patch generation, plus quantified methods for assessing false positives and patch quality, and new features driven by maintainer feedback (GitHub Security Advisory reporting, dependency risk notifications, severity truncation).

## Evidence and limitations

Data is company self-reported from opt-in projects, so self-selection bias may inflate patch rates (more active maintainers fix more); patch quality comparisons may be confounded (maintainers may handle harder issues themselves); repeated scans of the same version vary by about 11%, and receiving no finding does not mean a project has no vulnerabilities.

[Source](https://www.anthropic.com/research/oss-scanner-dec-2026)
