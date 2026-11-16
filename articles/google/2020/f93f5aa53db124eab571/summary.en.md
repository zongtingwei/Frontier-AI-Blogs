---
article_id: f93f5aa53db124eab571
source_content_hash: 1c7ea41c6f7e2b2db59b30eae1428e22dd066ccbc84ebacc842ff6068ace904c
source_summary_hash: 7ed643116363bb731f7c8711031c47d3bdf18d1344f1ef4854a45071a6a7289f
generated_at: '2026-11-16T12:42:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: officially shut down on January 19, 2021
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:12+00:00'
  input_hash: 43d4be88938044834c15afd60224be79c9c6f2ded8b774506418292779bdf21f
---

# Google App Maker will be shut down on January 19, 2021

The blog announces that due to low usage, Google App Maker will be turned down gradually during 2020 and officially shut down on January 19, 2021. New app creation ends April 15, 2020; existing apps stop working on January 19, 2021, while Cloud SQL data remains retained per GCP account policies. Google recommends AppSheet for business process automation, App Engine for app development, or Google Forms for data collection, as apps cannot be directly migrated.

## Practical use

Admins and developers can use the turndown schedule to plan app review, export, and deletion (export the app, delete it, delete the associated Cloud project), and evaluate the recommended alternatives.

## Evidence and limitations

Cloud SQL data is retained per GCP policies; App Maker app data can be exported from the editor until January 19, 2021; admins received a CSV of app usage stats; alternatives were recommendations at the time, not automatic migration paths.

[Source](https://workspaceupdates.googleblog.com/2020/01/app-maker-update.html)
