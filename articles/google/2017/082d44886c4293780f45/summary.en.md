---
article_id: 082d44886c4293780f45
source_content_hash: 78f7fac216a31e44b1702bfc97c482a7b6ca614129d564ee76f33a4b9c6bb6d2
source_summary_hash: d7607cebda098be70a4e75ace007b9468fec8ad25d9a5887192c71638a4fe6ed
generated_at: '2026-11-16T12:43:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we’re rolling this feature back and will re-launch once we’ve made
  some improvements
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:22+00:00'
  input_hash: 3fd0e25dca50ffa2105e94590159d091f4dcfb2127eff7f06cee103c2583c2ea
---

# Protecting Corporate Data on Non-Compliant Managed Android Devices (Later Rolled Back)

The blog described a then-new behavior for the Google Apps Device Policy app: when a work profile or company-owned Android device was determined non-compliant, access to non-critical apps (e.g., Gmail) would be disabled, with users notified and apps re-enabled once the device complied. Critical apps like Dialer were unaffected. However, a January 25, 2018 update stated that, based on feedback, the feature was being rolled back and would re-launch after improvements.

## Practical use

Documents the intended Device Policy handling of non-compliant devices and the fact that this feature was rolled back in January 2018, useful for reviewing historical behavior.

## Evidence and limitations

The feature was rolled back roughly a month after publication and did not persist as planned; this post reflects the original design and the rollback notice only, not a currently active behavior.

[Source](https://workspaceupdates.googleblog.com/2017/12/protecting-corporate-data-on-non-compliant-android-devices.html)
