---
article_id: b13bb0814755d6835c3f
source_content_hash: 010bc5e255b02fcc233271b699f52b5826a039dac7b59bb7c4b843697ebbb2b3
source_summary_hash: c47ceeca6dd4459ec9f1a9d05865aaf51d252617bcd0183bedd216d4023506d9
generated_at: '2026-11-16T11:34:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: COOP is a web security feature designed to isolate the web applications
  from untrusted origins.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:00+00:00'
  input_hash: 181217db46bd674950b9072f4cbd1e29d68bb52abe410b96d3601dc7ce4920c5
---

# Gmail uses COOP to restrict cross-site search attacks

The blog announced plans for Gmail to enable Cross-Origin Opener Policy (COOP), isolating untrusted origins and preventing attackers from obtaining Gmail window handles to protect against handle-dependent cross-site search side-channel attacks and make cache probing harder. Websites and extensions accessing Gmail popup properties, invoking window functions, or reading the opener might need code changes using extension APIs or independent logic. Enforcement was scheduled to begin on January 20, 2026, with rollout potentially taking longer than 15 days.

## Practical use

This helps website and browser extension developers identify dependencies on Gmail window interactions and plan compatibility changes using chrome.tabs or messaging APIs.

## Evidence and limitations

Administrators and end users needed no action and had no corresponding settings. The source described protection mechanisms and migration requirements without measuring attack success rates; it characterized cache probing as weakened rather than completely eliminated.

[Source](https://workspaceupdates.googleblog.com/2025/10/protecting-gmail-users-from-xs-search.html)
