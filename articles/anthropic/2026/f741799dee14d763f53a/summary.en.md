---
article_id: f741799dee14d763f53a
source_content_hash: 37c272e1a7fad3426b600be0267ba8996c29ab2b756d9b78c5bff386603364b6
source_summary_hash: c7d2111e9d031102086460066e4d1c4969854f64f33aff97ce574c08b7c135b0
generated_at: '2026-12-04T12:17:29+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The Claude apps gateway is now available as a self-hosted control plane
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:30+00:00'
  input_hash: fc85917b93e8f39084a87f4a3341a2ae6d669f33a6140a9c4b7559dcee4f17c2
---

# Claude Apps Gateway Provides a Self-Hosted Control Plane for Claude Code Cloud Deployments

The blog introduced the Claude apps gateway as a self-hosted control plane for running Claude Code on Amazon Bedrock, Google Cloud, or Microsoft Foundry. It provided corporate SSO login, centrally enforced policy, role-based access, and per-user cost attribution. It replaced a cloud credential for every developer, settings pushed to every laptop, and separate spending-visibility tooling. The gateway ran as a single stateless Linux container backed by PostgreSQL; onboarding and offboarding consisted of adding or removing developers in the identity provider.

## Practical use

It supports centralized identity, access, policy, and cost-attribution management for multi-cloud Claude Code deployments while simplifying developer onboarding and offboarding.

## Evidence and limitations

Organizations had to operate the Linux container and PostgreSQL themselves, and only three cloud platforms were listed. The blog provided no independent validation of security, reliability, or cost savings.

[Source](https://claude.com/changelog/claude-apps-gateway)
