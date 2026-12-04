---
article_id: b8642ee40317de8f166a
source_content_hash: 8f6babdfd1c39969b8779bd7a17e34d6383522cc9dc1d30ac5feec405f04a9ff
source_summary_hash: c6eab15c7739f4046e9dc6add680d481625e457da43e7b8505f799debaf0b277
generated_at: '2026-12-04T12:16:47+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: In beta, admins can now manage Claude Desktop on third-party clouds
  from the Enterprise Admin Console
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:47+00:00'
  input_hash: 832d176bc4d9f5f6cc9f718c3fba7e6968411327e6f2706dd0646bb53beea74f
---

# Enterprise Admin Console Manages Claude Desktop on Third-Party Clouds

The post announced a beta allowing admins to manage Claude Desktop on third-party clouds from the Enterprise Admin Console without pushing an MDM profile or running a bootstrap server. Admins could configure the inference method, MCP servers, plugins, users, and role-based access. The console was optional, MDM profiles and bootstrap servers remained available, apps received settings when users signed in, and model requests continued to the organization's inference provider on Amazon Bedrock, Google Cloud, or Microsoft Foundry. Eligible organizations first had to ask their Anthropic representative to set up the deployment, then sign in at claude.ai/admin-settings.

## Practical use

It centralizes desktop configuration and access control for third-party-cloud deployments without eliminating existing MDM or bootstrap workflows.

## Evidence and limitations

The beta applied only to Claude Desktop on third-party clouds and required Anthropic to configure the organization for its deployment.

[Source](https://claude.com/changelog/desktop-enterprise-admin-console-beta)
