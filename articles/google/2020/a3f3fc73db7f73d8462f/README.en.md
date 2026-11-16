# New system to improve data loss prevention (DLP) in Google Drive

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-01-28

This blog introduces a new DLP system for Google Drive, located at Admin console > Security > Data Protection, existing alongside but separate from the legacy system. It offers nested conditions, volume-based detection, finer detection thresholds, targeted detection of comments/body/title, a DLP incident management dashboard, Dry Run testing, 90+ predefined content detectors, and roles-based admin access.

## Practical use

Admins can learn how to configure more granular DLP policies, monitor environments without blocking via Dry Run, migrate from the legacy system by manually recreating rules, and scope policies to groups or OUs.

## Evidence and limitations

The feature is OFF by default and controlled at the domain, OU, or group level; available only to G Suite Enterprise, G Suite for Education, G Suite Enterprise for Education, and Drive Enterprise customers, not G Suite Basic, Business, or Nonprofits; rules do not carry over, requiring manual migration.

[Source](https://workspaceupdates.googleblog.com/2020/01/new-DLP-system-for-Google-drive.html)
