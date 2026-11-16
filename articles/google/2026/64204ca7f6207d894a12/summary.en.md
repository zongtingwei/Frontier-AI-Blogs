---
article_id: 64204ca7f6207d894a12
source_content_hash: 812493419abdd4a53d67838fbcac1cd4b7af9507c42f6ae4fa64264e0ff4dbac
source_summary_hash: f2d7fcdda33d51bdcff189fcb61e0acf578251699fcf5298181cf0506d2c29bc
generated_at: '2026-11-16T11:31:08+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: When a data regions policy is applied to an organizational unit or
  group
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:09+00:00'
  input_hash: 336816c840859a68fd1ce6889888b7c018944e45220dfe7226c282b88660edd7
---

# Google Apps Script data regions support reaches general availability

The blog announced general availability of Apps Script data regions support, automatically following data location policies assigned to organizational units or groups. Coverage included script project files, code, manifests, trigger metadata, and key-value storage, with regional execution and runtime processing depending on the edition; Enterprise Plus and Frontline Plus supported both storage and processing, while Education Standard and Plus supported storage only.

## Practical use

The announcement provides a basis for planning script automation where data residency controls are required and checking storage and execution location requirements against edition capabilities.

## Evidence and limitations

Regional controls do not establish compliance with every obligation. The source stated that organizations enabling the Drive and Docs disablement toggle in advanced settings would have non-regionalized Apps Script services disabled starting in September 2026; custom cloud logging and external services required separate consultation of developer guidance and should not be assumed to have regional guarantees.

[Source](https://workspaceupdates.googleblog.com/2026/09/data-regions-support-for-google-apps-script-now-generally-available.html)
