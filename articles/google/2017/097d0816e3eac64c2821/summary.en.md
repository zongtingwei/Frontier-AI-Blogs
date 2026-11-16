---
article_id: 097d0816e3eac64c2821
source_content_hash: 0a1c890e6aa273e79dda9ddccf701c983d56cd8ad3cd4783674ba0718990a3c8
source_summary_hash: 779044de5e3ea5110f6533bfdfb949e796357f2f4ff614b292d066c447396c06
generated_at: '2026-11-16T12:52:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Existing Realtime API client applications will continue to work normally
  until
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:52:54+00:00'
  input_hash: d4949490168d9fceaf8efe1ddd4e9173defb33cb6f7deb7b1b33f2a594a9f28c
---

# Google Announces Deprecation of Realtime API with Specific Decommission Timeline

The G Suite official blog announces the deprecation of Google Realtime API, launched in 2013, in favor of storage solutions such as Cloud SQL, Firebase Realtime Database, and Cloud Firestore. The blog gives a concrete timeline: from November 28, 2017 the API is unavailable to new projects, documents become read-only on December 11, 2018, and the API shuts down on January 15, 2019 while a JSON export mechanism remains.

## Practical use

Helps developers using the Realtime API understand exact deprecation milestones; a migration guide explains how to export Realtime document data and import it into Cloud Firestore, useful for planning storage migration of collaborative apps.

## Evidence and limitations

Content reflects the 2017 decision; API status and alternatives are as described at that time. The alternatives are not a direct analog to the Realtime API, and migration effort must be assessed by each team.

[Source](https://workspaceupdates.googleblog.com/2017/11/committed-to-storage-apis-retiring.html)
