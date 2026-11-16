---
article_id: 2f3eda2fe7927219e03f
source_content_hash: 3682ffef73f36fbd7ffc72fea1bbe183c02639522797fd8809d4c38e4a22a017
source_summary_hash: 336448dd574ff2b19e0f32aef3b16985e8a44b42d6fc44abcdd3c9865392b4c5
generated_at: '2026-11-16T11:44:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: You can now use the Admin console to detect and monitor additional
  Meet hardware issues
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:18+00:00'
  input_hash: a948c75208da88e6c1d514190298b4f0d9b240d17f64a5c42f056e13228f5aa5
---

# Google Meet hardware management adds monitoring for peripheral issues

The Google Meet hardware Admin console adds detection and monitoring for missing displays, controllers, default cameras, default microphones, default speakers, and default whiteboard cameras. These issues appear in peripheral status and the issue timeline, with email and SMS alerts supported; admins can also clear previously configured default peripherals from the device details page.

## Practical use

Admins can use the new statuses and alerts to identify missing room equipment sooner, investigate room health centrally, and remove incorrect default-peripheral settings when needed.

## Evidence and limitations

A missing-display issue should generally open only when the display is actually disconnected, but behavior can vary with manufacturers’ CEC implementations and should be tested. Missing-controller issues open only when no eligible touch controller or remote control is connected; rollout was staged, so issue data and alerts could be temporarily delayed.

[Source](https://workspaceupdates.googleblog.com/2023/06/monitor-more-google-meet-hardware-issues.html)
