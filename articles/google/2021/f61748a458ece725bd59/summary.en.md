---
article_id: f61748a458ece725bd59
source_content_hash: 6b5f6e1603fa529aece645b15b27f8d19f142eb225a7b0ce1fbfc86cfbe18fa5
source_summary_hash: 4d952da431c42ef8eb358e5287e3139c89d0d27df78879b186bd0844cf24f187
generated_at: '2026-11-16T12:40:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: VirusTotal provides an investigation layer on top of alerts but isn’t
  being used directly for detection or alerting
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:40:59+00:00'
  input_hash: 19034f5b7a2b56f1368f488c4cede8f90b311aff79424fe3f43ba02aacf88eac
---

# Alert Center Enrichment with VirusTotal Threat Context

The blog described direct VirusTotal report enrichment in Google Workspace Alert Center: when an alert contains a supported domain, file hash, or IP address, administrators can view a Standard report, while paid VirusTotal users can automatically receive an Enhanced report. The integration supports investigation and remediation rather than detection or alerting; Google shares relevant information with VirusTotal only when an administrator requests a report for a specific entity.

## Practical use

Useful for adding reputation, timing, related indicators of compromise, and threat-graph context while investigating Workspace security alerts.

## Evidence and limitations

VirusTotal is an investigation layer over alerts, not a detection engine. Enhanced features depend on paid subscription and login status, and availability was limited to the Workspace editions listed in the post. Further research on the VirusTotal website counts toward standard quota.

[Source](https://workspaceupdates.googleblog.com/2021/07/virustotal-alert-center-integration-generally-available.html)
