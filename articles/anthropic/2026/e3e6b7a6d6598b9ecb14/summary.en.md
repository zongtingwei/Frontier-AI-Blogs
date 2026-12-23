---
article_id: e3e6b7a6d6598b9ecb14
source_content_hash: ddc197b1b2edc5224845b9f4299f4b080709f7cdfcb05262d24643934b560f7a
source_summary_hash: 75d59a59409ced907fb17033be39c381e2cbf8af50467cf9d75c3e1fd459816e
generated_at: '2026-12-23T01:40:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 594 projects have enrolled, and their maintainers have patched 21,337
  scanner-reported issues
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:51+00:00'
  input_hash: 9e6073de1de919117ae6193e59b6be8f29c7e166863239acf1ab2d7446bb836e
---

# OSS Scanner: Early results and updates

Anthropic's OSS Scanner, an opt-in open source vulnerability scanning tool launched in October 2026, has enrolled 594 projects whose maintainers have patched 21,337 scanner-reported issues. As of December 15, 85,077 reports were sent with an overall 25% fix rate (36% for high and critical severity), a median fix time of 6.6 days (4.7 days for critical). External expert review found 99/100 high and critical findings met its coordinated vulnerability disclosure (CVD) criteria, with 78% agreement on severity ratings; 84% of reports included at least one Claude-reviewed patch, and only 0.2% of Claude patches merged unmodified were reverted within 14 days, versus 2.3% for maintainer-written patches. New features include GitHub Security Advisories reporting, dependency risk notifications, custom report and patch guidelines, severity thresholds, and an average API cost of about $79 per report.

## Practical use

Quantifies the effectiveness of automated vulnerability discovery and disclosure: fix rates, fix times, scanning thoroughness, false positives, patch acceptance and rollback rates, and per-report cost estimates. Open source maintainers can use this to decide whether to opt in and how to configure threat models, severity thresholds, and report/patch guidelines; security teams can reference its CVD process, expert validation, and patch quality metrics when designing their own automated vulnerability reporting workflows.

## Evidence and limitations

Maintainers self-selected into scanning, so fix rates may be biased by self-selection; the patch quality comparison may be confounded (maintainers tend to handle more complex bugs themselves). Scanning the same version and code varies by about 11%; severity ratings are judgment calls that the scanner may over- or under-estimate; low-severity findings are more likely ordinary bugs or hardening suggestions; absence of findings does not mean a project is vulnerability-free. As of the December 2026 report the tool was not yet cost-optimized, cannot fully automate patches, and fixes often still require human involvement.

[Source](https://www.anthropic.com/research/oss-scanner-dec-2026)
