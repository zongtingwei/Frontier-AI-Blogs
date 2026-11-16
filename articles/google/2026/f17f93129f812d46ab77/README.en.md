# Google Drive ransomware detection and bulk file restoration reach general availability

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-30

The blog announced general availability of ransomware detection and file restoration following their September 2025 beta, with Google reporting that its new AI model detected 14 times as many infections as during beta and that thousands of users had tested restoration. Detection on computers running Drive for desktop would pause syncing and notify users and administrators, while users could bulk restore file versions from before infection. Both features were enabled by default and could be disabled by administrators.

## Practical use

Provides guidance for configuring sync suspension, alerts, and bulk recovery, and highlights the need for Drive for desktop version 114 or later for detection alerts; older versions would still pause syncing.

## Evidence and limitations

The 14-fold figure was Google's comparison of infection detection counts, without samples, false-positive rates, or independent validation, and should not be interpreted as a 14-fold improvement in detection rate. File restoration covered all Workspace customers, Workspace Individual subscribers, and personal accounts; detection was restricted to the listed Business, Enterprise, Education, and Frontline editions and depended on administrator settings.

[Source](https://workspaceupdates.googleblog.com/2026/03/ransomware-detection-and-file-restoration-for-Google-Drive-now-generally-available.html)
