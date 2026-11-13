---
article_id: f1f7d4f8001b4288ac8c
source_content_hash: fe0055f737cac3181449cb5172a7233569a816389725c22d44871c5c91ed6a6c
source_summary_hash: 1771b8f605c6d366fea228d6014ea419321c81367ec204c3cdd44875dcd19081
generated_at: '2026-11-13T10:47:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: What we had been treating as one weird bug was actually *two* separate
  crash populations.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: 217a4bbe8e64f73768987d0bbac16439a1d9daab6f87f3d58e6d014c0f8b3942
---

# Core dump epidemiology: fixing an 18-year-old bug

The article recounts a Rockset investigation into anomalous crashes: using ChatGPT to write scripts, the team batch-analyzed a year's worth of core dumps and split what they thought was one failure into two populations—host-specific stack pointer anomalies and a GNU libunwind exception-handling race. The latter still read invalid in-stack data after restoring the stack pointer and could be overwritten by signal handlers. The team isolated the problem hosts, switched to libgcc, and submitted a reproducer and fix upstream, stressing the value of good aggregate data for fault attribution.

## Practical use

Offers a reference troubleshooting path for hard-to-reproduce low-level faults: automatically classify dumps, cluster by host, time, and software characteristics, then analyze each class's mechanism in depth.

## Evidence and limitations

The hardware register corruption was not reproduced in controlled stress tests; the evidence rests mainly on fault clustering and its disappearance after isolation. Race frequency was estimated at an order of magnitude and should not be treated as a precise measurement.

[Source](https://openai.com/index/core-dump-epidemiology-data-infrastructure-bug)
