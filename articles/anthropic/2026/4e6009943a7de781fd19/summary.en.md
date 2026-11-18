---
article_id: 4e6009943a7de781fd19
source_content_hash: 3f23861a3401ac5f1673992ffa08c6e49fdbb7a7d66b43e45d966af6fad34de6
source_summary_hash: 349771cfb64db0638449d2bda62b8d82ed176ec27e88be16f1baa51a5e712759
generated_at: '2026-11-18T03:11:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: from 90 days to 30 days for high- and critical-severity issues
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:12:06+00:00'
  input_hash: 874eae9f8a2e4529ac169caead51ae47ee620b4d32b09e36c9d3145d6d091900
---

# Updating our coordinated vulnerability disclosure policy timelines

Anthropic announced it is shortening its coordinated vulnerability disclosure windows from 90 days to 30 days for high- and critical-severity issues and 45 days for others, effective for vulnerabilities reported on or after January 1, 2027. Related changes include escalation to external coordinators after 15 days of maintainer non-response and publication of full technical details 30 days (down from 45) after a patch is released. The rationale is that improved model vulnerability-finding capability means the same vulnerabilities are being independently rediscovered by different models more often, making the old timelines obsolete.

## Practical use

Helps security researchers, maintainers, and vulnerability reporters understand the new timelines and process changes so they can plan reporting and remediation; maintainers can also apply for support programs such as OSS Scanner and Claude for Open Source.

## Evidence and limitations

The new timelines apply only to vulnerabilities reported on or after January 1, 2027; actively exploited vulnerabilities still get a 7-day window, and AI findings without human review fall outside the new policy. Details follow the official policy as published at the time of the blog post.

[Source](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines)
