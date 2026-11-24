---
article_id: b53558d620676ec22ad8
source_content_hash: ef40376e08259a9cb13348beac518c8b257238c2c353e3343a546dbe4e287388
source_summary_hash: 789e660fa7c8c94db4aff2e97e8d7b28b4cc6f1ef9f1081686ce7b4f3a58e163
generated_at: '2026-11-24T06:04:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: neither Anthropic nor any cloud providers retain enterprises' data
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:41+00:00'
  input_hash: 870bcdb552fd209f486f987e4542ee4b756cc19360f55121fc05a27d1705e25c
---

# Zero data retention with Enterprise Frontier Safeguards is now in beta

Anthropic has opened its Enterprise Frontier Safeguards (EFS) product for public beta. EFS provides automated safety monitoring while maintaining zero data retention: enterprises store inputs and outputs in their own storage, and neither Anthropic nor cloud providers retain the data. The monitoring system analyzes cross-request abuse patterns on the customer's own infrastructure, and when risks are found it generates a Safety Case containing no input or output content for enterprise review. After EFS was announced in September, it was privately tested with more than 100 customers, including a quarter of the Fortune 100.

## Practical use

Shows how industries with strict data-control requirements (such as healthcare, finance, and legal) can obtain cross-request abuse detection under zero data retention; useful for evaluating data-sovereignty and security compliance options when deploying Claude in enterprises, and for access via channels like AWS Bedrock and Google Cloud.

## Evidence and limitations

This is an official vendor product announcement, not an independent evaluation; customer quotes are company-reported. The specific attack cases cited come from the vendor's September 2026 threat intelligence report and are not independently verified; product availability and features should be checked against official documentation.

[Source](https://claude.com/resources/articles/zero-data-retention-with-enterprise-frontier-safeguards)
