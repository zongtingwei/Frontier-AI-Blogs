---
article_id: 622824935711b37cabe9
source_content_hash: eb804fb3988c15f0dc4e883884508f5f97865491e713106db5c9797b10291911
source_summary_hash: ab610632f1bd01e28059413ea95acbd0eaa3db1c8779eb60d19d5365adfcb2e8
generated_at: '2026-11-16T11:34:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: file syncing will be paused when ransomware is detected.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:37+00:00'
  input_hash: 966066fcfb56aba09833d465989228ad13b7ff6f1ae317a3523761e8c99eacbe
---

# Google Drive introduces ransomware detection and file restoration in beta

The blog introduced two beta features: computers with Drive for desktop would pause syncing when ransomware was detected and notify users and administrators; users could restore multiple files to versions preceding the infection. Both features were enabled by default with administrator controls; detection alerts required client version 114 or later, while older versions would still pause syncing. Administrator settings began rolling out on September 30, 2025, followed by a gradual rollout of detection and restoration on October 14.

## Practical use

Provides deployment guidance for client upgrades, alert configuration, and bulk restoration to help administrators plan ransomware incident response.

## Evidence and limitations

These were beta features at the time, and the post provided no detection accuracy or restoration success rates. File restoration covered all Workspace customers, Workspace Individual subscribers, and personal accounts; detection was limited to Business Standard/Plus, Enterprise Starter/Standard/Plus, Education Standard/Plus, and Frontline Standard/Plus. Actual access depended on administrator settings.

[Source](https://workspaceupdates.googleblog.com/2025/09/ransomware-detection-file-restoration-google-drive.html)
