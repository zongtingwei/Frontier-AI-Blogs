---
article_id: cd0840a39c2cdc292d74
source_content_hash: 26df1e16e6bbe28b82991c7ea42daa778aef8dc4b01a443ef2e91469a6ac3450
source_summary_hash: c66977de099be74887a45989c0fe3b2f8c32a96f405b1aeb926f8d13329a7d73
generated_at: '2026-12-04T12:16:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: After a request leaves the session's virtual machine
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:35+00:00'
  input_hash: bf74c3c27a838c04bb31c6d4665e180ae00a006e9fdb42037a92212594bf6e8e
---

# Network Secrets for Claude Code Cloud Environments

The changelog says users can store an API key or token as a network secret in an Anthropic-hosted Claude Code cloud environment, allowing Claude to call the API from a session without seeing the key. After a request leaves the session's virtual machine, Anthropic's agent proxy adds the key only for requests to listed hosts, keeping it outside the VM. Environment variables remain available and readable by environment users. The feature was generally available on Pro, Max, Ultra, and Team plans, while Enterprise Owners could add secrets.

## Practical use

This provides an additional way to configure third-party API access for cloud coding sessions without placing the key inside the VM, alongside existing environment-variable workflows.

## Evidence and limitations

The proxy adds keys only for requests to listed hosts. Availability was limited to supported hosted environments, plans, and administrative roles, and the feature did not remove the need to control access to environment variables.

[Source](https://claude.com/changelog/network-secrets-for-claude-code)
