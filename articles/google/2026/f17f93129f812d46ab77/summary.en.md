---
article_id: f17f93129f812d46ab77
source_content_hash: 2546c64b55491923b2c393adfedfbd48947a8940311f2269b26f599e0d6cb33d
source_summary_hash: f1749688176e14990c7a12cb49baaaa4e13ee45265a43c76afa0d0e45711ec76
generated_at: '2026-11-16T11:32:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our latest AI model is detecting 14x more infections, leading to even
  more comprehensive protection.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:32:29+00:00'
  input_hash: 76a64e2efe5a9c966cc19c8a6eac4d1140e3f4b51b13fc402aff47ca859f33af
---

# Google Drive ransomware detection and bulk file restoration reach general availability

The blog announced general availability of ransomware detection and file restoration following their September 2025 beta, with Google reporting that its new AI model detected 14 times as many infections as during beta and that thousands of users had tested restoration. Detection on computers running Drive for desktop would pause syncing and notify users and administrators, while users could bulk restore file versions from before infection. Both features were enabled by default and could be disabled by administrators.

## Practical use

Provides guidance for configuring sync suspension, alerts, and bulk recovery, and highlights the need for Drive for desktop version 114 or later for detection alerts; older versions would still pause syncing.

## Evidence and limitations

The 14-fold figure was Google's comparison of infection detection counts, without samples, false-positive rates, or independent validation, and should not be interpreted as a 14-fold improvement in detection rate. File restoration covered all Workspace customers, Workspace Individual subscribers, and personal accounts; detection was restricted to the listed Business, Enterprise, Education, and Frontline editions and depended on administrator settings.

[Source](https://workspaceupdates.googleblog.com/2026/03/ransomware-detection-and-file-restoration-for-Google-Drive-now-generally-available.html)
