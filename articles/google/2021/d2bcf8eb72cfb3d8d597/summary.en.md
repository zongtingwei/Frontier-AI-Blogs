---
article_id: d2bcf8eb72cfb3d8d597
source_content_hash: 88221ca3e124271d454c230957bcf04c8302be35dba39ca9a2c3507c99580d51
source_summary_hash: ea5b27db1445727567e75ad84248dda709af730812c0d27c2139f2a88cad812a
generated_at: '2026-11-16T11:52:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Average CPU usage, Connection delay, Microphone audio level
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:21+00:00'
  input_hash: f0047634a3406d734d8bada27e06ed77ad36930e7ec4497b969a259bf1f8f3b4
---

# New graphs for metrics over time in Meet Quality Tool

Google added detailed metrics-over-time graphs for endpoints in the Meet Quality Tool. Clicking any endpoint in the meeting timeline lets admins view charts of average CPU usage, connection delay, microphone audio level, received audio level, and sent/received video packet loss; in-progress meetings can be refreshed for near-real-time values. The blog gives an example of an admin diagnosing video loss as a temporary network connection issue.

## Practical use

Enables admins to troubleshoot meeting audio/video issues at finer granularity, such as distinguishing network failures from device performance problems.

## Evidence and limitations

Available metrics for any endpoint depend on the device and Meet client used; the feature targets admins and has no end-user impact.

[Source](https://workspaceupdates.googleblog.com/2021/09/new-graphs-for-metrics-over-time-in-meet-quality-tool.html)
