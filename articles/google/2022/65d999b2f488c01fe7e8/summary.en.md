---
article_id: 65d999b2f488c01fe7e8
source_content_hash: d16d74bb57831893697789bd92f677c0e42b89a87f41c9faf5a3d4dbfc4b8604
source_summary_hash: 9e141839c081725f92962dbe64b28ba20f355fb2cdcad8cfe8a8ac0b0129e67e
generated_at: '2026-11-16T12:45:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Now, we’ve added the ability for admins to control who can view VirusTotal
  reports
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:36+00:00'
  input_hash: b8563887e2bb55fd5fd6bf6ae6cd6f7fa2f8e3ddc2c0dd94a397c9d3cce10ca3
---

# New Delegated VirusTotal Privilege in the Alert Center

The blog introduces delegated control over access to VirusTotal reports in the Alert Center. Previously, any administrator with the Alert Center privilege could access all VirusTotal reports; administrators can now control which administrators may view them. After rollout, some administrators may lose access and super administrators may need to re-provision it through Admin Privileges > View VirusTotal Reports.

## Practical use

Useful for limiting sensitive threat-investigation reports to administrators with appropriate responsibilities and managing VirusTotal investigation access through delegated privileges.

## Evidence and limitations

The blog states that VirusTotal provides an investigation layer on top of alerts and is not used directly for detection or alerting, and that Google shares no customer information with VirusTotal. The feature is limited to the Workspace editions listed in the post.

[Source](https://workspaceupdates.googleblog.com/2022/05/delegated-admin-virustotal-privilege.html)
