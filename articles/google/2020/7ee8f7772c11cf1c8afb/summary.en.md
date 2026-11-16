---
article_id: 7ee8f7772c11cf1c8afb
source_content_hash: 69f424846613cec4ec292e909e1bbcefae342372ab1cf0f40f3644a6738fea63
source_summary_hash: 283e1c412c0974f7ad128aaadac2ba85fe7415e32533ac382f8db1510c51c335
generated_at: '2026-11-16T12:42:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This backup feature is limited to WhatsApp at launch, but other apps
  could be added
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:29+00:00'
  input_hash: 99622d82171148836d489a19e1aa3c0e240895e68d967e9e2d1c45eaa763c67c
---

# New Admin Controls for Third-Party App Backups in Google Drive

Admins gained a setting to control whether Android users can back up third-party app data (WhatsApp only at launch) to G Suite accounts; previously all users with Drive enabled could back up such data with no specific control. Once the rollout completed, these backups did not count against G Suite storage quotas. WhatsApp backups were Android-only and backups not updated for one year were automatically removed. The feature is an additional service not covered by the G Suite Terms of Service.

## Practical use

Admins can locate the setting (Admin console > Apps > Additional Google Services > Third-Party App Backups), control it at the domain, OU, or group level, and understand storage and expiry rules; users can view and delete backups in the Drive Storage section.

## Evidence and limitations

WhatsApp only at launch; users cannot view backup contents in Drive, only use them to restore; disabling the feature may trigger user notifications; the post's original statements on storage quotas and rollout timing were corrected on February 19, 2020.

[Source](https://workspaceupdates.googleblog.com/2020/02/third-party-app-backups-google-drive.html)
