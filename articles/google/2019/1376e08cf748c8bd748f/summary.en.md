---
article_id: 1376e08cf748c8bd748f
source_content_hash: ecaf9e2318521fc0af606564820a82e8e965fdcf17d54b4962462c8e8dffaadf
source_summary_hash: 8a691fa7626af1be8f4061779e490505fd5e5595628635033c371627be3cf9b4
generated_at: '2026-11-16T12:53:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: anomalous alert activity for Google Drive
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:06+00:00'
  input_hash: 4529ff9a8405102a0b7f699e2f770502f3d5be1620c787fe897911acc767557d
---

# G Suite Alert Center Anomaly Detection Beta: Google Drive Data Exfiltration Alerts

Google announced a beta of anomalous alert activity for Google Drive in the G Suite alert center (a September 25, 2019 update notes the beta is closed and no longer accepting applicants). Machine learning models analyze security signals within Drive to flag potential data exfiltration or policy violations from unusual external sharing and download behavior, adding two alert types: Drive External Sharing Anomalous Activity and Drive Download Anomalous Activity alerts. The alert center integrates with the security center investigation tool so admins can launch remediation directly.

## Practical use

Admins can use this to understand the alert types and eligible editions offered at the time, and evaluate its use for detecting unusual external sharing and download behavior.

## Evidence and limitations

Only available to G Suite Enterprise and G Suite Enterprise for Education; not available to Basic, Business, G Suite for Education, or Nonprofits editions; impacts admins only; the beta closed on September 25, 2019.

[Source](https://workspaceupdates.googleblog.com/2019/07/anomaly-detection-gsuite.html)
