---
article_id: c14af885ed4c8e06704f
source_content_hash: 7e930e638d4ce91b8d15b1b673dbf3481ddc7b088d2d2d5af9bf8171800d7b39
source_summary_hash: e572f4710df6adb192271a0d30d5eb3dcd2ed6326982ef6f833aad5a66a6c239
generated_at: '2026-11-16T11:39:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can turn on client debug logs in the Admin console to get detailed
  information
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:25+00:00'
  input_hash: 77d74d6be37a7e6b45f1438063acd11520e92d7682fe49bf5e768de495309c5a
---

# Google Meet eCDN adds client debug logs

The blog introduces client debug logs for Google Meet Enterprise Content Delivery Network, helping administrators understand how eCDN configuration affects clients in different parts of a private network. The logs include device status, the network assigned to the client, and performance statistics such as transfer rates and peer connections, supporting rule monitoring, bandwidth-target optimization, and troubleshooting.

## Practical use

Administrators can use the information to verify that eCDN rules behave as intended and locate configuration effects during deployment and support work.

## Evidence and limitations

The logs provide configuration and performance information, but the blog gives no specific bandwidth-savings figures or independent performance evaluation; the feature was gradually rolling out to all Workspace customers at the time.

[Source](https://workspaceupdates.googleblog.com/2024/10/google-meet-ecdn-client-debug-logs.html)
