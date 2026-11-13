---
article_id: b085c7f1762bfee8ae1c
source_content_hash: af8acac351e705f4b6db7dacc7a9eae54bb9c3b1429173a4bd5f029319dbf157
source_summary_hash: e894fdfb7e3803223a113872fab225aa07579b3303860a2d1013a08e3f4e5421
generated_at: '2026-11-13T10:41:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: EFS works by storing data in cloud infrastructure controlled by the
  customer, not Anthropic.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:17+00:00'
  input_hash: 7dbbe1a37f321541f8ea6eb335096f336540cfdbd4649cf17c421920524e1c18
---

# Developing Enterprise Frontier Safeguards with our customers

Anthropic announces Enterprise Frontier Safeguards (EFS), a planned system that combines enterprise data privacy with cross-session abuse detection through customer-controlled cloud storage and automated monitoring. The system analyzes rolling traffic for signs of severe abuse or credential compromise and routes alerts to customers for review without Anthropic employees manually viewing content; customer-owned storage, encryption keys, and fully automated review are optional. The rollout was planned in phases at the time, with no additional Anthropic fee, though cloud storage and related operations may cost customers.

## Practical use

Gives regulated enterprises an architecture reference for evaluating AI safety monitoring, clarifying how data custody, encryption control, automated analysis, and human handling can be split between the vendor and the customer.

## Evidence and limitations

The scheme does not immediately delete all activity data; data can be retained in customer-controlled environments for monitoring. The article provides no detection accuracy figures or real deployment validation, and supported platforms and timing were plans as announced.

[Source](https://www.anthropic.com/news/enterprise-frontier-safeguards)
