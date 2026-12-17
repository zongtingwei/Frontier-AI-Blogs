# Offering Zero Data Retention for frontier models

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-19

OpenAI describes Zero Data Retention for eligible API customers: prompts and responses are not retained after processing, customer content is not exposed to OpenAI staff for review, and enterprise data is not used for training without explicit consent. Because severe risks may only emerge across multiple interactions, OpenAI is previewing Private Safety Processing, an automated system that identifies patterns across related interactions and returns narrowly defined safety signals without OpenAI personnel accessing the underlying content. In ZDR deployments content stays on customer-controlled infrastructure, or is encrypted with customer-controlled keys when OpenAI provides storage; a September 22, 2026 update announced phased rollout to API customers.

## Practical use

Helps evaluate deployment options combining ZDR with cross-interaction safety monitoring: customers can learn how risk signals are generated and adjudicated for law enforcement, how to investigate alerts and appeal themselves, and what safety exceptions apply.

## Evidence and limitations

This is an official preview and planned update; Private Safety Processing was only being tested with early customers and rolling out in phases, with no technical white paper published alongside. Statutory exceptions exist: suspected CSAM images are retained even in ZDR deployments for human review and reporting.

[Source](https://openai.com/index/offering-zero-data-retention-for-frontier-models)
