# Google Meet hardware updates alert, time zone, log, and reboot settings

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

The blog previewed Meet hardware administration updates: separate email and SMS alert controls; time zone options based on initial setup, manual selection, IP address, or location; consolidation of three log-upload controls; and device state reporting for all customers. Scheduled reboots would change from intervals of one to seven days to specific weekdays; migration would retain daily reboots, map intervals of two to six days to Monday and Thursday, and map seven days to Monday, with old and new settings coexisting for two to three weeks.

## Practical use

Administrators could use the guidance to check migrated reboot schedules, alert channels, and data-sharing settings, and use device health and network connectivity information for troubleshooting.

## Evidence and limitations

The new time zone feature did not support devices without ChromeOS. If any of the three original log settings was disabled, the consolidated setting would default to off; it would default to on only if all three were enabled. Reboot settings applied at the organizational-unit level and respected device dates and time zones. This was a configuration-change announcement scheduled for gradual rollout from August 21, 2025, rather than a reliability evaluation.

[Source](https://workspaceupdates.googleblog.com/2025/08/meet-hardware-settings-update-reboot-alert-log-time-zone.html)
