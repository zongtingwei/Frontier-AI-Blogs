---
article_id: 63c44c947f2ad0d87a0c
source_content_hash: 239f6753dbd9a43f0229d25057b2081216a05090000b372e939d19605ccd0f76
source_summary_hash: 9369b933798c719454b0d49ccc1fb826a97dd51e66409bc3a8413ddfeacfeec3
generated_at: '2026-11-16T11:33:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The audit events contain quality metrics about both direct media delivery
  from Google's servers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:50+00:00'
  input_hash: 9466c3375e3c363e8f4699fbe658f908e98a26b5464af832d83b0a3830594af9
---

# Google Meet expands live-stream quality metrics to support network tuning

The blog introduced additional quality metrics in audit events recorded for Meet live-stream viewers, helping administrators understand viewing quality and identify network configuration changes that might improve it. The metrics cover both direct media delivery from Google's servers and peer-assisted delivery when eCDN is used; administrators could access them through the Admin SDK, and the announcement stated that they were already available.

## Practical use

Provides a reference for investigating live-stream viewing quality, comparing the two media delivery paths, and identifying possible network adjustments.

## Evidence and limitations

The source provides no detailed metric definitions, diagnostic thresholds, or measured results from network adjustments. Audit events are recorded for live-stream viewers across all Google Workspace customers, but hosting streams requires an eligible Workspace license.

[Source](https://workspaceupdates.googleblog.com/2025/11/fine-tune-network-meet-live-streaming-metrics.html)
