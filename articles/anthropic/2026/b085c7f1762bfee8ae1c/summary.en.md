---
article_id: b085c7f1762bfee8ae1c
source_content_hash: bb4f90c8c877afdf43cb8cea8142d9e51e242f7cfbba4cc12ae92806c9862a45
source_summary_hash: 8b3d8287d16aa5c4f0d8ffe3b72481d0bb2cd66cf1470a5a6fe87f6f502dd37f
generated_at: '2026-12-03T01:54:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: storing data in cloud infrastructure controlled by the customer, not
  Anthropic
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:45+00:00'
  input_hash: ff83f89a4906b9652a8cfaf84b46027f3caef35734720e8fd1e1a435547a984d
---

# Developing Enterprise Frontier Safeguards with our customers

Anthropic announced Enterprise Frontier Safeguards (EFS), combining zero data retention (ZDR) with abuse-detection monitoring. Data used for monitoring is stored in cloud infrastructure controlled by the customer (e.g., Amazon S3, Azure Blob Storage, Google Cloud Storage) with customer-managed encryption keys and access policies; an automated system detects severe abuse signals across sessions and accounts and sends them directly to customers without Anthropic human review. The offering was designed with input from over 100 industry customers, is planned for phased rollout starting that fall, and carries no extra charge from Anthropic.

## Practical use

Helps readers understand how regulated enterprises can balance data privacy with cross-time, cross-account abuse detection, and illustrates a typical enterprise AI safety monitoring design: customer-managed storage, automated review, and monitoring signals handed to the customer for action.

## Evidence and limitations

The content is an official Anthropic product announcement describing a planned phased rollout; actual availability, supported platforms, and pricing details depend on subsequent official statements. Abuse detection is limited to the company's self-described automated signal identification, with no quantitative effectiveness data such as detection rates.

[Source](https://www.anthropic.com/news/enterprise-frontier-safeguards)
