---
article_id: b5db9fdcb7fc4bb39497
source_content_hash: 9fd582a2beaafa898c0fc25b14a37ad60a47021c8653c010b1dc7166cf50e4ca
source_summary_hash: a92f822c587169a9177168be8bd83c3e6e84d91bcd482d20be52756248d3f94c
generated_at: '2026-12-04T12:17:20+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: If your organization uses Claude Desktop through AWS, Google Cloud
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:20+00:00'
  input_hash: b741a7fa5f98d204870b234bca862c88d723760704179baa76fee37fcbc3addf
---

# Full Claude Desktop App Supports Three Cloud Deployments

The post announced that organizations using Claude Desktop through AWS, Google Cloud, or Microsoft Foundry could access chat, Claude Cowork, and Claude Code in one beta app, with a separate policy key for each surface to control access. Inference ran through the configured cloud provider and conversation history was stored locally; IT teams could deploy using per-user SSO, MDM policy templates, and an offline installer, while a Microsoft 365 connector could run entirely on the device.

## Practical use

Organizations on the three cloud platforms gained a unified desktop interface with per-feature authorization, local history storage, and several enterprise deployment controls.

## Evidence and limitations

The post described beta functionality and deployment methods without specifying operating-system support, cloud-specific differences, or security evaluations; local storage and on-device connector operation were not presented as independently verified security findings.

[Source](https://claude.com/changelog/claude-desktop-on-your-cloud)
