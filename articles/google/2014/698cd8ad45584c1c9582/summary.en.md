---
article_id: 698cd8ad45584c1c9582
source_content_hash: 4dcb619aca1454e5c2b6573329800803fd70dc9329811b9dc1a96629cfafdcc9
source_summary_hash: 778706ed1731a40d88d3f23c7f441a9b09c5d71f014d1106525105aa3945cf28
generated_at: '2026-11-16T12:57:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Chrome will be prompting Windows users whose settings appear to have
  been changed
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:18+00:00'
  input_hash: 12e5750de598c5d3ab63bfe780c6491f70d1f3b25520664a799d50ff1c5002fa
---

# Cleanup for Hijacked Chrome Extensions and Settings

The blog says that some Chrome extensions were bundled with malicious programs that attempted to hijack browser settings. Chrome would prompt Windows users whose settings appeared changed to restore factory defaults; clicking Reset disables installed extensions, apps, and themes, while apps are automatically re-enabled the next time they are used.

## Practical use

It gives affected Windows users a way to restore browser defaults and selectively re-enable extensions afterward.

## Evidence and limitations

The prompt targets Windows users whose settings appear to have changed, and resetting disables extensions, apps, and themes; the post gives no detection accuracy estimate.

[Source](https://workspaceupdates.googleblog.com/2014/01/hijacked-chrome-extensions-cleanup.html)
