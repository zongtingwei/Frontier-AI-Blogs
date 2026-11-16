# Google Workspace adds Warn mode for Context-Aware Access

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-11

The blog introduced a “Warn” action for new or existing Context-Aware Access (CAA) levels, assignable by organizational unit or group. Users who did not meet access conditions would receive a warning with reasons and remediation guidance but could still proceed; persistent device and session noncompliance would trigger a warning once every 48 hours, with sent and viewed events available for auditing. A gradual rollout was scheduled to begin on August 5, 2025, with up to 15 days for visibility.

## Practical use

Administrators could prompt users to take actions such as updating their operating systems before enforcing access blocks, and track notifications through warning sent and viewed records.

## Evidence and limitations

Warn mode itself does not block access, and the source provides no quantitative evidence of security improvements or reduced administrator workload. Availability covered Frontline Standard/Plus, Enterprise Standard/Plus, Education Standard/Plus, Enterprise Essentials Plus, and Cloud Identity Premium; the security investigation tool was available only to select customers.

[Source](https://workspaceupdates.googleblog.com/2025/08/context-aware-access-levels-warn-mode.html)
