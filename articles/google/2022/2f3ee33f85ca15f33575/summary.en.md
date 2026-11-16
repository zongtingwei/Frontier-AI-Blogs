---
article_id: 2f3ee33f85ca15f33575
source_content_hash: f944263ae8a2dedb4396d1b5738a29ec2a49c045ece0fadb50619dc7983858d7
source_summary_hash: 6dafe66076926224c6a6f400c47a0f76b7fbea97193a8d8238a0a766061159d7
generated_at: '2026-11-16T11:51:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re launching a beta for a new Directory Sync solution which can
  make it quicker and easier
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:52+00:00'
  input_hash: ec445e9ed5fd6b0a2caff399700e2f0b90cac4b7128dea6175e359d2a50f6f7b
---

# Directory Sync Beta: Cloud Synchronization for Users and Groups

Google launched a Directory Sync beta to synchronize Microsoft Active Directory user and group data with a Google Cloud directory. The cloud-based solution runs continuously on an automatic schedule, provides integrated reporting in the Admin console, supports multiple Active Directory sources, and reduces the need for on-premises sync software and exclusion rules. The initial beta supports only Active Directory users, groups, and a limited set of attributes.

## Practical use

Useful for administrators seeking cloud-based directory synchronization with less on-premises hardware and deployment maintenance, plus centralized filtering, searching, and alert configuration for reports.

## Evidence and limitations

The initial beta supports only Active Directory user and group synchronization with limited attributes; additional attributes, OU mapping, and more data types were future plans. If the LDAP server is on-premises or outside Google Cloud, Cloud VPN or Cloud Interconnect is required.

[Source](https://workspaceupdates.googleblog.com/2022/01/directory-sync-beta.html)
