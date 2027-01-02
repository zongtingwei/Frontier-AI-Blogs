# Developing Enterprise Frontier Safeguards with our customers

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-01

Anthropic introduces Enterprise Frontier Safeguards (EFS), combining zero data retention (ZDR) with automated safety monitoring for misuse detection. Monitoring activity data can be stored in the customer's own cloud accounts (e.g., Amazon S3, Azure Blob Storage, or Google Cloud Storage) using customer-managed encryption keys, access policies, and audit logs, with detected anomaly signals sent directly to the customer without Anthropic human review. EFS was co-developed with over 100 customers across finance, healthcare, manufacturing, telecom, legal, retail, and the public sector, plus AWS, Google Cloud, and Microsoft Azure; it supports Claude Code, Claude Enterprise, Claude Platform, Amazon Bedrock, Google's Agent Platform, and Microsoft Foundry, with a phased rollout planned for that fall and no fee charged by Anthropic.

## Practical use

Helps enterprises in regulated industries gain cross-session, cross-account misuse detection while preserving zero-data-retention privacy. Security, compliance, and procurement teams can use it to assess whether vendor audit, data storage, and human-review processes meet internal regulatory requirements, and learn that each control is optional, does not affect model behavior, API pricing, or rate limits.

## Evidence and limitations

This is a product announcement; EFS is not fully available at publication, with only a phased rollout planned for that fall and access via a form. No concrete detection results, false-positive rates, or deployment data are provided, and the blog's stated misuse-detection capabilities (e.g., detecting signs of offensive cyber or biological capabilities, credential leakage signals) are official descriptions that are independently unverified; data storage costs are billed normally by the customer's cloud provider.

[Source](https://www.anthropic.com/news/enterprise-frontier-safeguards)
