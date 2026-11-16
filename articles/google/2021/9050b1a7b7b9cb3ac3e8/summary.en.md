---
article_id: 9050b1a7b7b9cb3ac3e8
source_content_hash: b9b597af21526b1a64e204218710da1ec0c7dbe61880fca1629dbc022b6490e0
source_summary_hash: b74aebf5115bb4eccfefe97911c9e5816e05c7257013343f8b030aeecbdc80b9
generated_at: '2026-11-16T12:43:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Beginning today, admins can also use the Security Investigation tool
  to view VirusTotal reports to gain richer information regarding Gmail event logs
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:43:41+00:00'
  input_hash: da9d495c47ff2c8354ae15b6c1c293e1d85308cc6e69d4cfc7edf06a128bc8f4
---

# VirusTotal Integration with the Security Investigation Tool

The blog announces that administrators can view VirusTotal reports for Gmail events in the Security Investigation tool, adding file identification, threat reputation, and threat-spread timing; Enhanced reports also include multi-angle detection, related IOCs, interactive threat graphs, and metadata. VirusTotal receives attachment hashes only after an administrator chooses to view a report, and that data is shared with the broader security community.

## Practical use

It can support investigations of suspicious attachments, account inconsistencies, and potential malware by adding context for threat relationships and response prioritization.

## Evidence and limitations

VirusTotal serves as an investigation layer here and does not perform detection or alerting. Report content depends on edition, privilege, and paid subscription; availability is limited to certain Enterprise and Education editions. Examples do not establish device infection or maliciousness.

[Source](https://workspaceupdates.googleblog.com/2021/10/virustotal-security-investigation-tool-integration.html)
