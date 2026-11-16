---
article_id: 39c9de6657194ef975f2
source_content_hash: 2245669a108ffc731eb13906fd23c30ac87335ed8cb205cf4f29febbcda77587
source_summary_hash: 06e93fadaf86ab17f9501462465ff7d2becede4b4f5623a79bc40ea356682533
generated_at: '2026-11-16T11:38:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we’re expanding IRM to be applicable to all users, including file writers
  and owners
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:51+00:00'
  input_hash: 884bd99793c2df5d0fa28436533a718708a1bd04a65185091993f8353fde2aa0
---

# Google Drive Enhanced IRM Extends Download, Print, and Copy Restrictions to All Roles

The blog introduced Enhanced IRM applied through DLP rules, extending restrictions previously limited to viewers and commenters to all users, including editors and owners, and removing download, print, and copy entry points across Drive, Docs, Sheets, and Slides on all platforms. Restricted editors and owners could still copy and paste within the same document, but could not paste outside it. Administrator settings took precedence over owner settings, with gradual rollout scheduled to begin on January 9, 2025, taking up to 15 days for visibility.

## Practical use

Supports sensitive-file permission policies that preserve editing within a document while restricting users with write access from exporting content through the listed functions.

## Evidence and limitations

Only administrators could apply IRM to all roles; owners could still restrict only viewers and commenters. Standard IRM was available to all Workspace customers, but DLP and Context-Aware Access conditions were limited to the Enterprise, Education, Frontline Standard, Enterprise Essentials, and related editions listed in the source. The text did not establish protection against every form of data exfiltration.

[Source](https://workspaceupdates.googleblog.com/2025/01/enhanced-irm-for-google-drive-data-loss-prevention.html)
