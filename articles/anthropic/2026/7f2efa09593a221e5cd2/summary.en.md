---
article_id: 7f2efa09593a221e5cd2
source_content_hash: 27f8d3dd46dd90140a15dfa0473cb744536d1f3e4dd323fc34a8b2a67b272333
source_summary_hash: 55ea85c5e0619c6bc86227b2a5a11af00a6da250d8ee2e101d4850da4d89bfb6
generated_at: '2026-12-04T12:17:35+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: so there's no long-lived API key to store, rotate, or leak
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:35+00:00'
  input_hash: 913e6b932e9e65eff44cc0e541c2405c4712ba7f4ee5ba1b97e39242b2aeed00
---

# Workload identity authentication for the Claude API without static keys

The blog says workloads could authenticate to the Claude API using short-lived OIDC tokens from an existing identity provider, avoiding a long-lived API key that must be stored, rotated, or could leak. Supported providers and systems included AWS IAM, Google Cloud, GitHub Actions, Kubernetes, Microsoft Entra ID, Okta, and SPIFFE. WIF covered all Claude API endpoints, including access through SDKs and Claude Code. Users configure issuers and federation rules in the Claude Console, while SDKs handle token exchange and refresh.

## Practical use

It connects existing cloud or CI/CD identity systems to the API and reduces static-credential storage and rotation.

## Evidence and limitations

The source does not detail provider-specific configuration, token lifetimes, migration steps, or security evaluation results.

[Source](https://claude.com/changelog/workload-identity-federation)
