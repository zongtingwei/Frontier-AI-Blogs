---
article_id: a3f3fc73db7f73d8462f
source_content_hash: c2f98762f8cc22424293234531ca269c0fb8fdd5eb37392899c9a76ee2378304
source_summary_hash: 1205878e31ef6ec739c95ed8100b797343eac61bf97b3381963b536ad6ab0c6a
generated_at: '2026-11-16T12:42:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The new system is separate from the legacy Drive DLP system
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:07+00:00'
  input_hash: d513827f6f91ad1f13a368f3282ae6d0c799529a8507d38ebe2c76313bdef41a
---

# New system to improve data loss prevention (DLP) in Google Drive

This blog introduces a new DLP system for Google Drive, located at Admin console > Security > Data Protection, existing alongside but separate from the legacy system. It offers nested conditions, volume-based detection, finer detection thresholds, targeted detection of comments/body/title, a DLP incident management dashboard, Dry Run testing, 90+ predefined content detectors, and roles-based admin access.

## Practical use

Admins can learn how to configure more granular DLP policies, monitor environments without blocking via Dry Run, migrate from the legacy system by manually recreating rules, and scope policies to groups or OUs.

## Evidence and limitations

The feature is OFF by default and controlled at the domain, OU, or group level; available only to G Suite Enterprise, G Suite for Education, G Suite Enterprise for Education, and Drive Enterprise customers, not G Suite Basic, Business, or Nonprofits; rules do not carry over, requiring manual migration.

[Source](https://workspaceupdates.googleblog.com/2020/01/new-DLP-system-for-Google-drive.html)
