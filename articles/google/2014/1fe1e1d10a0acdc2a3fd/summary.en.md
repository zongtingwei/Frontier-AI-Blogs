---
article_id: 1fe1e1d10a0acdc2a3fd
source_content_hash: 95f444311d488cb5fac5de47e95b08dab32ece7550adeda6bc379ee7db927687
source_summary_hash: 581cef60bfb6d08ca5c4d6b894cb67c0a7a2b9822de33008cde0fb48eef7dd75
generated_at: '2026-12-17T05:37:22+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Any service dependent on the Calendar GData API
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:22+00:00'
  input_hash: 6abb2ab64866fca59fbae2db8b5b5f94427273b6003e5ce5e55e7414b5cb4a04
---

# Deprecation schedule for the Calendar GData API and Google Calendar Connectors

The blog stated that Calendar GData API v1 and v2 had been deprecated when API v3 became available in November 2011 and were then scheduled to shut down on November 17, 2014. Services depending on the older API, including Google Calendar Connectors (GCC), would no longer work as intended. GCC users were instructed to adopt Calendar Interop or build their own connectors that synchronize with API v3.

## Practical use

It identifies the shutdown deadline and two replacement paths for GCC and legacy API users, helping define migration targets and development options.

## Evidence and limitations

The announcement does not include Calendar Interop setup instructions, custom connector implementation details, a compatibility inventory, or confirmation of the shutdown's execution.

[Source](https://workspaceupdates.googleblog.com/2014/06/calendar-gdata-api-google-calendar.html)
