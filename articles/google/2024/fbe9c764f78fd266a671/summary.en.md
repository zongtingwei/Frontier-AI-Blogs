---
article_id: fbe9c764f78fd266a671
source_content_hash: d50e00d0e75b33d3342df306ac349b6a34b7534a661ff2d6416c33ec51cc0e84
source_summary_hash: 208ab1c5c38de8b787efe9c96518757c9cc2855a7292c8956f9123cae1355f86
generated_at: '2026-11-16T11:42:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Multi-party approvals will be required for the following settings
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:25+00:00'
  input_hash: 9791d981fbdc3280a12c39b0f3823b9427938fa736abd25c9fe8986f11e2f390
---

# Protecting sensitive admin actions with multi-party approvals

Google introduced multi-party approvals, requiring one administrator to approve sensitive setting changes initiated by another administrator. Protected settings include 2-Step Verification, account recovery, Advanced Protection, Google session control, Login Challenges, and Passwordless in beta; approvers can inspect the affected scope and before-and-after configuration, and approved actions execute automatically.

## Practical use

Organizations with multiple super administrators can add review to high-risk identity and login changes, reducing the likelihood of unauthorized or accidental modifications.

## Evidence and limitations

The feature is off by default and is limited to eligible Workspace editions with at least two super administrator accounts. The announcement said extended rollout began April 9, 2024 and could take longer than 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html)
