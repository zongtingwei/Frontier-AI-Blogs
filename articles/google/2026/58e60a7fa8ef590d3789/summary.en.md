---
article_id: 58e60a7fa8ef590d3789
source_content_hash: 1c8a312b1fbe4a13de79e459fa40d0620d619b1b5c8080c2739c2a459b4f43b9
source_summary_hash: 8d42e8c3d8d90afcca1e34e5ae7a7bafb7345811e8f4b52f949c42d01424c67b
generated_at: '2026-11-16T11:31:50+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: DBSC reduces the risk of session theft and makes it meaningfully more
  difficult
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:52+00:00'
  input_hash: 7d96d4423abf207c21052c93b0805e569c9a4a14c9160875207f0e08b541beec
---

# DBSC Reaches General Availability in Chrome on Windows to Reduce Stolen Session Cookie Risks

The blog announced that Device Bound Session Credentials (DBSC) in Chrome on Windows moved from beta to general availability, strengthening post-login security by binding session cookies to the device used for authentication and reducing the risk of stolen cookie exploitation. It was enabled by default for Workspace, with no administrator option to disable it or end-user setting; administrators could combine it with context-aware access and inspect binding event logs in the security investigation tool. The announcement stated that gradual rollout began on May 25, 2026, with visibility taking up to 60 days.

## Practical use

Security administrators could use the announcement to understand changes to post-login session protection, monitor DBSC binding events through audit logs, and assess integration with context-aware access.

## Evidence and limitations

The announcement concerned Chrome on Windows and listed availability for all Workspace customers, Workspace Individual subscribers, and personal Google account users. It claimed reduced session theft risk without quantitative testing and did not guarantee prevention of all malware attacks or account takeovers.

[Source](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html)
