# Gmail Security Sandbox Beta: Deep Malware Scanning for Attachments

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-10

The blog introduced Security Sandbox for Gmail beta, which virtually executed attachments in an isolated environment before delivery and analyzed their operating-system side effects to detect previously unknown malware, embedded scripts, and zero-day threats. Administrators could configure deep-scanning and quarantine rules by organizational unit; detected malware went to spam by default or could be quarantined, with reporting available in the G Suite Security Center. Affected messages could be delayed by several minutes while scanning completed.

## Practical use

Useful for administrators who needed pre-delivery inspection beyond conventional detection for messages containing macros, JavaScript, or other potentially sophisticated malicious behavior.

## Evidence and limitations

This was a beta feature at the time, off by default and available only to G Suite Enterprise and G Suite Enterprise for Education. The article provided no quantitative results for detection rate, false positives, scan-time distribution, or delivery impact.

[Source](https://workspaceupdates.googleblog.com/2019/04/gmail-security-sandbox-advanced-malware-protection.html)
