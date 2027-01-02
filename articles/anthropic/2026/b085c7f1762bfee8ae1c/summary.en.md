---
article_id: b085c7f1762bfee8ae1c
source_content_hash: 5c9edd83c9fcf4932e1a03e88b9f5a03f2e291e9b4fdb4435804d8d315c55ab6
source_summary_hash: 9170afb7eb51b2ce81f5cee35207c68dc9cd42bce1ca606a8ebfedab683887f5
generated_at: '2027-01-02T14:28:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a solution that combines the privacy of zero data retention (ZDR) with
  state-of-the-art safeguards for detecting misuse
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:29:38+00:00'
  input_hash: 1e692bcf850648afce00bdd814bf366bbe4bde167522a95448ae9fd6e902c81a
---

# Developing Enterprise Frontier Safeguards with our customers

Anthropic introduces Enterprise Frontier Safeguards (EFS), combining zero data retention (ZDR) with automated safety monitoring for misuse detection. Monitoring activity data can be stored in the customer's own cloud accounts (e.g., Amazon S3, Azure Blob Storage, or Google Cloud Storage) using customer-managed encryption keys, access policies, and audit logs, with detected anomaly signals sent directly to the customer without Anthropic human review. EFS was co-developed with over 100 customers across finance, healthcare, manufacturing, telecom, legal, retail, and the public sector, plus AWS, Google Cloud, and Microsoft Azure; it supports Claude Code, Claude Enterprise, Claude Platform, Amazon Bedrock, Google's Agent Platform, and Microsoft Foundry, with a phased rollout planned for that fall and no fee charged by Anthropic.

## Practical use

Helps enterprises in regulated industries gain cross-session, cross-account misuse detection while preserving zero-data-retention privacy. Security, compliance, and procurement teams can use it to assess whether vendor audit, data storage, and human-review processes meet internal regulatory requirements, and learn that each control is optional, does not affect model behavior, API pricing, or rate limits.

## Evidence and limitations

This is a product announcement; EFS is not fully available at publication, with only a phased rollout planned for that fall and access via a form. No concrete detection results, false-positive rates, or deployment data are provided, and the blog's stated misuse-detection capabilities (e.g., detecting signs of offensive cyber or biological capabilities, credential leakage signals) are official descriptions that are independently unverified; data storage costs are billed normally by the customer's cloud provider.

[Source](https://www.anthropic.com/news/enterprise-frontier-safeguards)
