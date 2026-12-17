---
article_id: aa0307a13311f4efccca
source_content_hash: 619f06157ef3210b0479a9fbf82bbddd90486cc816a28f008b560b849cb2f39f
source_summary_hash: c46239f12efe24134f908a1a29372e0bbc2e79ff8780cbfee0b79843c8a5e937
generated_at: '2026-12-17T05:41:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Any service dependent on v1 or v2 of the Google Calendar API will no
  longer work as intended
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:39+00:00'
  input_hash: b82395de6aef05ddcc2fb0666a7e7bfadbc4306973f4d272639bf75bd85ffedf
---

# Deprecated Google Calendar APIs (v1, v2) shutting down on November 17th, 2014

The blog announces that the deprecated Google Calendar API v1 and v2 will stop working on November 17, 2014. This decision was first announced in November 2011 and reiterated in June 2014. After the shutdown, any service depending on v1 or v2 will no longer work, so developers must migrate to Google Calendar API v3 beforehand.

## Practical use

Reminds developers still relying on the old Calendar APIs to check their services and migrate to v3 before the deadline to avoid breakage.

## Evidence and limitations

This is only an official shutdown announcement from that time, applicable to the period before November 17, 2014. It does not cover migration details, and v3's specific features require consulting the documentation separately.

[Source](https://workspaceupdates.googleblog.com/2014/10/deprecated-google-calendar-apis-v1-v2.html)
