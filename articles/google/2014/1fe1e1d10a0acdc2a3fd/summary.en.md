---
article_id: 1fe1e1d10a0acdc2a3fd
source_content_hash: 95f444311d488cb5fac5de47e95b08dab32ece7550adeda6bc379ee7db927687
source_summary_hash: 43c0a4c375dfa2da613fc834fd538ea657deddeeaa8b7b2ef537048834a92ca6
generated_at: '2026-11-16T12:45:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We'll now be shutting down these older versions on November 17, 2014
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:45:14+00:00'
  input_hash: 6155ae369e65133a1f2f5770d153db086cfe15f65241101311013f1ec3e53f8e
---

# Calendar GData API / Google Calendar Connectors deprecation

The blog announced that Calendar GData API (v1, v2) would be shut down on November 17, 2014, following the deprecation announced in November 2011 when API v3 was released. Services depending on the older versions, such as Google Calendar Connectors (GCC), would no longer work as intended; GCC users should migrate to Calendar Interop or their own custom connectors built on API v3.

## Practical use

Helps administrators who used GCC or the older Calendar API confirm the shutdown date and plan migration.

## Evidence and limitations

The blog does not provide migration steps, which require the official support documentation; timing is as stated in the announcement.

[Source](https://workspaceupdates.googleblog.com/2014/06/calendar-gdata-api-google-calendar.html)
