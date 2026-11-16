# New Admin Controls for Third-Party App Backups in Google Drive

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-02-05

Admins gained a setting to control whether Android users can back up third-party app data (WhatsApp only at launch) to G Suite accounts; previously all users with Drive enabled could back up such data with no specific control. Once the rollout completed, these backups did not count against G Suite storage quotas. WhatsApp backups were Android-only and backups not updated for one year were automatically removed. The feature is an additional service not covered by the G Suite Terms of Service.

## Practical use

Admins can locate the setting (Admin console > Apps > Additional Google Services > Third-Party App Backups), control it at the domain, OU, or group level, and understand storage and expiry rules; users can view and delete backups in the Drive Storage section.

## Evidence and limitations

WhatsApp only at launch; users cannot view backup contents in Drive, only use them to restore; disabling the feature may trigger user notifications; the post's original statements on storage quotas and rollout timing were corrected on February 19, 2020.

[Source](https://workspaceupdates.googleblog.com/2020/02/third-party-app-backups-google-drive.html)
