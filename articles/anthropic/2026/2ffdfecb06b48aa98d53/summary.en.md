---
article_id: 2ffdfecb06b48aa98d53
source_content_hash: 7eb871a60e37d3d8987fafcb2bef793f9b57ea3b1336478d1da8e3a55e589038
source_summary_hash: e58ad12ac518a8f4f2045737411f8eb214a70c3059e8935d5745c4284ab0000f
generated_at: '2026-11-13T10:55:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The built-in browser is separate from your own. Claude never sees your
  tabs, bookmarks, or passwords.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: b6ccac04818955bf3443786f48a54276adf76cdfd6145d00e3039a334cc7820e
---

# Claude gets its own browser in Cowork

The desktop Claude Cowork app began rolling out a standalone built-in browser that can open webpages in a sidebar, read content, click, type, and fill forms without any extension, with per-site login-state import. It differs from Claude in Chrome, which operates on the user's existing tabs; using the built-in browser remotely via web or mobile still requires the desktop app to be online. Anthropic notes that safeguards like action review reduce but do not eliminate web prompt-injection risk.

## Practical use

Helps users choose between the built-in browser for standalone web tasks and Claude in Chrome for existing logged-in pages, and understand login migration, defaults, and cross-device requirements.

## Evidence and limitations

Plan coverage, platform support, and rollout timing reflect the state at publication, with Linux then in beta; browser isolation does not remove prompt-injection risk.

[Source](https://claude.com/resources/articles/cowork-built-in-browser)
