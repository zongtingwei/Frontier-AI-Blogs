---
article_id: b0982689f2df50743da2
source_content_hash: d16b3521fa4f2c60711b173e0ddd3664ea0bdf43d9e9072122f61f78d50dbfa7
source_summary_hash: 6b27e6f5fd4d2fedfd06b5394eb790443b48c67bfc877fe126db901072bfdfd2
generated_at: '2026-11-16T12:56:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we will now automatically turn on bulleted or numbered list mode
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:56:49+00:00'
  input_hash: 4fe0a02f579631db168920cb01707ec9e8791ab6547ffdc4add8a8e1ff24583d
---

# Automatic Lists and Backspace Undo for Autocorrections in Google Docs, Slides, and Drawings

Google Docs, Slides, and Drawings automatically detect lists from the first visible character of a paragraph: an asterisk or hyphen followed by a space becomes a bulleted list, while formats such as “1)”, “a.”, “I.”, and “(A)” become numbered lists. Automatic lists are enabled by default and can be disabled in Tools > Preferences; pressing Backspace immediately after an autocorrection undoes it, including restoring “(c)” after it was changed to the copyright symbol.

## Practical use

This reduces manual list-formatting steps and lets users quickly restore original text after an unwanted autocorrection.

## Evidence and limitations

The post describes the rules and default setting but provides no recognition-accuracy or other editor-behavior measurements.

[Source](https://workspaceupdates.googleblog.com/2014/09/automated-lists-backspace-to-undo.html)
