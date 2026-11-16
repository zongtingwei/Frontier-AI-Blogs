---
article_id: 0532f8dfbe8ab462e488
source_content_hash: 5c57d6c3dc68dc45daf841ec83670b6abe890578311b8e259a729910c0564e8a
source_summary_hash: c5abf8c66f3c2d1897dc48db87412ef3d6f10571d54f320761c79ea47079792e
generated_at: '2026-11-16T11:37:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: based on a user’s identity and the context of the request (location,
  device security status, IP address).
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:59+00:00'
  input_hash: bdeadb7458d3744bcb2a998f2598d0be078d53cf741c21f378b8c477599624ee
---

# NotebookLM adds administrator-configured Context-Aware Access policies

The blog announced that administrators could configure Context-Aware Access (CAA) policies for NotebookLM and NotebookLM Plus, adding access controls after the services became Workspace core services with enterprise-grade data protection. Policies could set different access levels based on user identity and request context, including location, device security status, and IP address, enabling granular access under organizational policies without a VPN. The announcement stated that the feature was already available to both Rapid Release and Scheduled Release domains at the time.

## Practical use

Administrators could use the announcement to plan conditional access rules for NotebookLM, such as combining device security status and request location when deciding whether to allow access to organizational resources.

## Evidence and limitations

At the time, CAA was available for Enterprise Standard and Plus, Education Standard and Plus, Enterprise Essentials Plus, Frontline Standard, and Cloud Identity Premium. The source provided no deployment tests, security-effectiveness metrics, or concrete policy examples.

[Source](https://workspaceupdates.googleblog.com/2025/03/context-aware-access-notebooklm-.html)
