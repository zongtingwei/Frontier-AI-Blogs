---
article_id: af95e86b40bbd34ae814
source_content_hash: 2487fcf75517f6570f24b7ca2e675128ccd31b412f42517c7ab6d2dc35d1c9a1
source_summary_hash: 6cba737310bf2e1d8d97026a4172d158f242ca727eb16d0ae2f76844946d312a
generated_at: '2026-11-16T11:35:41+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: admins can now independently control two distinct settings
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:43+00:00'
  input_hash: a0c27e20a9fc1638c2d56245b514f45894a455e1850ba3ae2af15ff567b829b0
---

# Google Forms Adds Separate Controls for External Responses and Sharing

The blog introduced two independent Forms administrator settings governing whether domain users could answer external forms and whether forms owned within the domain could accept external responses. Both overrides were enabled by default and could be applied by organizational unit, exempting form responses from the corresponding Drive external-sharing restrictions; disabling them applied the relevant Drive policies, potentially restricting external responses or submissions. The announcement said this could help reduce data exfiltration risks, with a gradual rollout to all Workspace customers beginning on June 17, 2025.

## Practical use

Administrators can define separate policies for collecting external form responses and allowing employees to complete external forms, and check whether the default overrides meet organizational requirements.

## Evidence and limitations

Disabling an override does not necessarily prohibit all external responses; the outcome depends on the corresponding Drive policy. End users had no setting for this feature, and the post supplied no quantitative validation of reduced data exfiltration risk.

[Source](https://workspaceupdates.googleblog.com/2025/06/new-admin-settings-to-control-google-forms-responses.html)
