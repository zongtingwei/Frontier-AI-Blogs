# Google Voice audit logs add call performance data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-30

In addition to date, call source, and call destination, Google Voice audit logs added per-call Round Trip Time, Packet Loss per 1000, and Jitter. The announcement said these fields could help administrators identify and troubleshoot potential network issues affecting call quality across an organization. Admins could view them in the Admin console under Reporting > Audit and investigation > Voice log events.

## Practical use

Network or voice administrators can inspect latency, packet loss, and jitter for individual calls to investigate call-quality problems and possible network causes.

## Evidence and limitations

The metrics are diagnostic indicators; the announcement provides no thresholds, causal validation, or measured quality improvement. Availability was limited to customers able to use the Security investigation tool.

[Source](https://workspaceupdates.googleblog.com/2023/05/more-performance-data-google-voice-audit-logs.html)
