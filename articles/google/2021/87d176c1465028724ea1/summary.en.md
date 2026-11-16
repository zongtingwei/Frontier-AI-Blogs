---
article_id: 87d176c1465028724ea1
source_content_hash: 74067e1d45e8c6235182976264e246830aad84846c21ab29e748a4d00528fee5
source_summary_hash: 7532849f5684b5406bec63da781227f4eefadb2252cc0dbc2ae9fafb8c73cb60
generated_at: '2026-11-16T12:41:27+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now configure Gmail IMAP settings at the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:27+00:00'
  input_hash: 3f64f88683cfc48b46f22f8068ac7ae57bb844d7dfee5b02a989859259410d29
---

# Manage Gmail IMAP Controls by Group

The blog introduces group-level configuration of Gmail IMAP settings in the Admin console, allowing organizations to define trusted mail clients with finer control. IMAP options are off by default and can be enabled at the domain, organizational-unit, or group level. End users can use only the IMAP clients approved by administrators.

## Practical use

This is useful for organizations that need different IMAP client access policies for different teams or groups while maintaining centralized control.

## Evidence and limitations

There is no end-user setting, and the feature was unavailable to Google Workspace Essentials customers. The blog gives configuration and rollout details but no evaluation of security impact or client compatibility.

[Source](https://workspaceupdates.googleblog.com/2021/12/manage-gmail-imap-controls-by-group-in.html)
