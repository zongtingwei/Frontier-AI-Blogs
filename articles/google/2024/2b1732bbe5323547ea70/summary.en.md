---
article_id: 2b1732bbe5323547ea70
source_content_hash: 4f9bff71d98956205b6d08a3e9373fdedc7aa47838b3ec4b91472a0ca5767c8b
source_summary_hash: 015ba00e646dbf5edba20ce4e6aebb1bd1a3334690ffcc153bc155519c99568a
generated_at: '2026-11-16T11:42:46+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: This new enforcement mode will require third-party extensions to use
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:46+00:00'
  input_hash: 87036c17f9730bb60b8da9b95a843ea2a2154d571dc9f5bfcf1b0e70209d22f5
---

# Trusted Types Extended to Gmail to Defend Against DOM XSS

Google extended Trusted Types to Gmail to reduce the risk of DOM cross-site scripting by limiting string-based use of DOM APIs. The new enforcement mode requires third-party extensions to use typed objects when assigning values to DOM APIs; developers can remove offending code, use safevalues or DOMPurify, or create a Trusted Types policy.

## Practical use

Useful for developers maintaining Chrome extensions that modify Gmail’s DOM, so they can update code before enforcement causes breakage.

## Evidence and limitations

There is no administrator control or end-user setting, and the feature does not eliminate all web security risks. Third-party extensions that are not made compliant may have their DOM manipulations blocked by the browser.

[Source](https://workspaceupdates.googleblog.com/2024/01/extending-trusted-types-to-gmail.html)
