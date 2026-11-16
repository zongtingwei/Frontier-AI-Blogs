---
article_id: defddf24bc17ba8d70d5
source_content_hash: f18246b74712a4b41706af847a384037f3a7e1ef8978923b88a0db27daebb942
source_summary_hash: 936f1a836c4785e9af774ea224b83c5283edbe0e68a9c776f816d2faa4b86615
generated_at: '2026-11-16T11:36:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This feature helps users identify potentially risky files and avoid
  phishing scams
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:53+00:00'
  input_hash: 55c9f305acb386f57f8bb0b789df926bec9e3377b956298928dc571a976e7881
---

# Google Workspace Adds Warnings for Externally Owned or Shared Files

The blog introduced file-level out-of-domain warnings: Google Docs, Sheets, and Slides files owned by or shared with someone outside the domain would display an “External” badge, with a details pop-up and an option to report abuse involving externally owned files. The feature was enabled by default and could be disabled by administrators at the domain and organizational levels; administrator settings began rolling out on April 28, 2025, while user visibility was scheduled to begin May 5 and take six weeks to complete.

## Practical use

Helps users identify external ownership or sharing during collaboration, providing a cue when assessing sensitive-information sharing risks and suspicious files.

## Evidence and limitations

For externally shared content, the badge would not appear if internal Google Groups had access, even when those groups included external members. Access by any service account triggered the badge, including internally owned service accounts. The announcement covered all Workspace and Cloud Identity customers; the badge alone did not establish that a file was safe or malicious.

[Source](https://workspaceupdates.googleblog.com/2025/04/out-of-domain-file-warnings-for-drive-docs-sheets-slides-files.html)
