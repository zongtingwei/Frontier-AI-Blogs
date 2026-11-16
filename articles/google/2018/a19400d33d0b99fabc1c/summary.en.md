---
article_id: a19400d33d0b99fabc1c
source_content_hash: 1803360878238cae7528194360f1a7b68e02ed30accaee45be5f43b2cca560c8
source_summary_hash: f9fbf793ff570dfc51b3694410cd3ba1d5fc687ff86e4da5ce2b2f87aa8a866b
generated_at: '2026-11-16T13:13:31+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When auto-provisioning is enabled for a supported third-party application,
  any users created, modified, or deleted in G Suite are automatically added
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:31+00:00'
  input_hash: b6fd4466a6edefcbfc985c863db1ed691d2cf3f6f6530c1bd4ae1c75565cd4bb
---

# Automatic User Provisioning Added for Four More Apps

G Suite added user auto-provisioning support for Kudos, 15Five, Rollbar, and Honey. When enabled for a supported third-party application, users created, modified, or deleted in G Suite are automatically added, edited, or deleted in that application, reducing the administrative work of maintaining accounts across multiple SaaS services. Education, Business, and Enterprise editions can enable auto-provisioning for all supported applications, while Basic, Government, and Nonprofit editions can configure up to three applications.

## Practical use

Useful for synchronizing employee onboarding, changes, and offboarding across multiple supported SaaS applications and reducing duplicate account administration.

## Evidence and limitations

The feature applies only to applications on the supported list, with edition-specific limits on the number of applications. The post does not describe synchronization delays, failure handling, or application-specific setup differences; rollout was gradual and could take up to 15 days.

[Source](https://workspaceupdates.googleblog.com/2018/03/automatically-provision-users-with-four.html)
