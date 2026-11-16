---
article_id: e3813e2aad25d4946fb2
source_content_hash: 4e5afff7022481f4f69d98f090781993a8de225ca76e83cdfb47ba201fa810b9
source_summary_hash: 68e8330ce33f20aaf749227441851f05d3128ae9b6e31d5cd25a10bc8a15bc95
generated_at: '2026-11-16T11:37:13+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: If you have ANY of the three original settings disabled, the new unified
  setting will be OFF
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:13+00:00'
  input_hash: be381a8b0e4b04209f8725f48c75a616c7be174a1bb632981ca6db4bcdab25ec
---

# Google Meet hardware updates alert, time zone, log, and reboot settings

The blog previewed Meet hardware administration updates: separate email and SMS alert controls; time zone options based on initial setup, manual selection, IP address, or location; consolidation of three log-upload controls; and device state reporting for all customers. Scheduled reboots would change from intervals of one to seven days to specific weekdays; migration would retain daily reboots, map intervals of two to six days to Monday and Thursday, and map seven days to Monday, with old and new settings coexisting for two to three weeks.

## Practical use

Administrators could use the guidance to check migrated reboot schedules, alert channels, and data-sharing settings, and use device health and network connectivity information for troubleshooting.

## Evidence and limitations

The new time zone feature did not support devices without ChromeOS. If any of the three original log settings was disabled, the consolidated setting would default to off; it would default to on only if all three were enabled. Reboot settings applied at the organizational-unit level and respected device dates and time zones. This was a configuration-change announcement scheduled for gradual rollout from August 21, 2025, rather than a reliability evaluation.

[Source](https://workspaceupdates.googleblog.com/2025/08/meet-hardware-settings-update-reboot-alert-log-time-zone.html)
