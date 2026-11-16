---
article_id: 714c650387e9a353e4b6
source_content_hash: 5b2caf21b8ad62f8b377764c6311cff831c7eb6a8e19d7cb403c0cfc03a63df4
source_summary_hash: 4b0127358c62c3e263b8591109658cd965ad6ba87994760aad5cbe2a5bdbc370
generated_at: '2026-11-16T12:56:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we are increasing the default quota for the Calendar API v3 by a factor
  of ten
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:28+00:00'
  input_hash: b2ced6fd8a2fc9cd61238ab063ae9c73364382b9c393f486c8a8f5d2df7ce145
---

# Calendar API v3 Default Quota Increased Tenfold

The official report says the default quota for Calendar API v3 was increased tenfold to 1 million requests per day, allowing an application to support ten times as many users without applying for more quota. Developers needing additional free quota could apply through the developer console, and the report recommends push notifications, incremental synchronization, larger page sizes, updating changed events, and exponential backoff.

## Practical use

Useful for scaling calendar integrations while reducing unnecessary polling and repeated full collection reads through push notifications and incremental synchronization.

## Evidence and limitations

The 1 million figure is the default daily quota stated in the report. Higher quota required an application, and actual capacity depended on approval and request patterns.

[Source](https://workspaceupdates.googleblog.com/2014/12/quota-for-calendar-api-v3-now-10-times.html)
