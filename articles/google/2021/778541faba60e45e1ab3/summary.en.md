---
article_id: 778541faba60e45e1ab3
source_content_hash: ebbc2e150def99df5cddf4122264d2fe3edfd5601534fdba2d13d97104371431
source_summary_hash: b1d23f5ce46ed2dc0ca8cbaf841b25f7f9b11c3e989d4694b76ce87d1f1f5b55
generated_at: '2026-11-16T11:52:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: there’s also a new option to specify a list of OAuth IDs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:44+00:00'
  input_hash: 757755d65dec76471c0759aef10f87d84036a4178145c8c1fed8dac4ce5b7e6e
---

# Enhanced admin controls for Gmail IMAP

The blog announced that admins can enable Gmail IMAP and Gmail POP separately and control IMAP access on a per-app basis in the Admin console. A new option allows specifying a list of OAuth IDs as approved IMAP clients; by default all IMAP clients are allowed, and only clients supporting OAuth can be restricted. The feature is off by default, can be enabled at the domain or OU level, and began gradual rollout on March 2, 2021.

## Practical use

Admins can tighten or refine IMAP/POP access policies for mail clients, for example allowing only default mail apps, reducing risk from unauthorized clients.

## Evidence and limitations

Off by default and requires admin enablement; only OAuth-supporting IMAP clients can be restricted; available to specific Google Workspace and G Suite editions but not Google Workspace Essentials; no end-user setting.

[Source](https://workspaceupdates.googleblog.com/2021/03/enhanced-admin-controls-for-gmail-imap.html)
