---
article_id: b7f0cf49b4d6825b9116
source_content_hash: 33c868283f941cd28df9881d7c1fdadab5427aa55b9568fe84f7b82114bed8a6
source_summary_hash: c7f043f64ad29c4d09caa50cd2fa336b9d87fcddabc5ebd4ae55d110f274c97d
generated_at: '2026-11-16T11:44:58+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: specific per-call performance information, including Round Trip Time
  Packet Loss per 1000 Jitter
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:58+00:00'
  input_hash: 13b41a2b4c8651a808623a260bd240990f387315d400e6b1fbdf27dec2793909
---

# Google Voice audit logs add call performance data

In addition to date, call source, and call destination, Google Voice audit logs added per-call Round Trip Time, Packet Loss per 1000, and Jitter. The announcement said these fields could help administrators identify and troubleshoot potential network issues affecting call quality across an organization. Admins could view them in the Admin console under Reporting > Audit and investigation > Voice log events.

## Practical use

Network or voice administrators can inspect latency, packet loss, and jitter for individual calls to investigate call-quality problems and possible network causes.

## Evidence and limitations

The metrics are diagnostic indicators; the announcement provides no thresholds, causal validation, or measured quality improvement. Availability was limited to customers able to use the Security investigation tool.

[Source](https://workspaceupdates.googleblog.com/2023/05/more-performance-data-google-voice-audit-logs.html)
