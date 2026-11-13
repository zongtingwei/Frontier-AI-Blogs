---
article_id: 456f45e3b460b1c90fdf
source_content_hash: c624b4c3c0f03e4bd1d993dfa43d0135999d56ce2282eacc9a726c36d333bbdd
source_summary_hash: 7787d2443ae418e153a647566d9837fa2fdbc3b479e0e8939280106732f57c23
generated_at: '2026-11-13T10:47:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Of these, 90.6% (1,587) have proved to be valid true positives
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:15+00:00'
  input_hash: fbc230d4ec85acaf6f8c21ef6a8a192bb3a420d8e230a1ccab1584f1b43a6042
---

# Project Glasswing: An initial update

Anthropic reports that Glasswing, with about 50 partners using Claude Mythos Preview, has found over 10,000 high or critical severity vulnerabilities, with the bottleneck shifting to verification, disclosure, and remediation. Across 1,000+ open source projects, 1,752 model-rated high or critical findings were reviewed, of which 90.6% were confirmed as real vulnerabilities and 62.4% retained their severity rating; the article extrapolates from this to potential scale. Of an estimated 530 reported high or critical vulnerabilities, 75 fixes were confirmed at the time of writing.

## Practical use

Helps distinguish between model discoveries, human confirmation, severity re-review, and actual remediation, and supports security teams planning triage capacity, disclosure, and patch deployment.

## Evidence and limitations

Many findings remain undisclosed or unreviewed; the near-3,900 figure for open source high/critical vulnerabilities is an extrapolation from current review ratios. Some disclosures are unverified, fix counts may be undercounted, and partner results plus model benchmark scores do not mean overall risk is eliminated.

[Source](https://www.anthropic.com/news/glasswing-initial-update)
