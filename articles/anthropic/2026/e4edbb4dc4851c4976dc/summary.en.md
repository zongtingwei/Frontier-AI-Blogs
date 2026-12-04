---
article_id: e4edbb4dc4851c4976dc
source_content_hash: b0b04bf5744f5b9f742b3828052c16cccabc191207ebc0f40015db58cbc5e7e8
source_summary_hash: d2ae2dfb6964a3090a7bf167684ced1e6630a667fd7094434c1f8e4f20c34d9a
generated_at: '2026-12-04T12:15:52+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: our real-time safeguards that screen individual requests to assess
  whether they might cause harm
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:52+00:00'
  input_hash: fbff5b986170ea51aeae845839b12933d89ecb5a993f090e9775e0bb65f21f0a
---

# Enterprise Frontier Safeguards Enters Public Beta

The blog announced Enterprise Frontier Safeguards (EFS) in public beta for eligible enterprise customers. Customers relying on legacy ZDR were protected by real-time classifiers that screened individual requests, but sophisticated attacks could span multiple queries while each request appeared harmless in isolation. EFS added automated safety monitoring to detect misuse patterns across many requests without Anthropic storing customer data; instead, the system analyzed data stored entirely on customer-controlled infrastructure. When monitoring identified a risk, it created a Safety Case that excluded inputs and outputs and could be read from cloud storage or through an API, including integration with security information and event management systems. Customers supplied their own storage for inputs and outputs. Once data was delivered to customer-controlled storage, neither Anthropic nor the cloud provider retained a copy. The stated guarantees were zero data retention, prompt deletion after inputs and outputs were written to the customer's storage, customer-controlled access policies, audit logging and encryption keys, no human review by Anthropic or cloud-provider personnel, automated-monitoring-only access, and no use of inputs or outputs for model or classifier training.

## Practical use

This gives legacy ZDR customers a basis for evaluating cross-request attack detection alongside customer-controlled storage, and for planning Safety Case integrations, access controls, audit logging, and encryption-key management.

## Evidence and limitations

The guarantees applied only after EFS was live with the customer's bucket. On the Claude Platform, a new bucket usually took effect within 10 minutes but could take longer; until then, data might go to Anthropic-managed storage. On Amazon Bedrock, EFS became live only after connecting the customer's Amazon S3 bucket, and AWS-managed storage retained prompt and response copies beforehand. On the Claude Platform, EFS covered Messages API requests only, excluding data stored by other features such as code execution containers and Files API uploads; Batch API and Claude Managed Agents were unsupported. The public beta was restricted to eligible enterprises' internal use on the Claude Platform, Claude Platform on AWS, Amazon Bedrock, and Claude on Google Cloud. Microsoft Foundry support was still forthcoming, and organizations with HIPAA readiness enabled could not obtain EFS. Depending on the platform, customers used Amazon S3 or Google Cloud Storage in their own accounts and paid their cloud provider for storage, reads, writes, key operations, and any applicable network transfer.

[Source](https://claude.com/changelog/enterprise-frontier-safeguards-is-now-available-in-beta)
