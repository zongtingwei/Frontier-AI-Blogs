# Developing Enterprise Frontier Safeguards with our customers

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-01

Anthropic announced Enterprise Frontier Safeguards (EFS), combining zero data retention (ZDR) with abuse-detection monitoring. Data used for monitoring is stored in cloud infrastructure controlled by the customer (e.g., Amazon S3, Azure Blob Storage, Google Cloud Storage) with customer-managed encryption keys and access policies; an automated system detects severe abuse signals across sessions and accounts and sends them directly to customers without Anthropic human review. The offering was designed with input from over 100 industry customers, is planned for phased rollout starting that fall, and carries no extra charge from Anthropic.

## Practical use

Helps readers understand how regulated enterprises can balance data privacy with cross-time, cross-account abuse detection, and illustrates a typical enterprise AI safety monitoring design: customer-managed storage, automated review, and monitoring signals handed to the customer for action.

## Evidence and limitations

The content is an official Anthropic product announcement describing a planned phased rollout; actual availability, supported platforms, and pricing details depend on subsequent official statements. Abuse detection is limited to the company's self-described automated signal identification, with no quantitative effectiveness data such as detection rates.

[Source](https://www.anthropic.com/news/enterprise-frontier-safeguards)
