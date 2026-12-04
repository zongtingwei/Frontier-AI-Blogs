---
article_id: 941f1b2c78336dd7851d
source_content_hash: 4ce2abcbfa613bb6ae1e921c59871ded153fc514319b69aeea79b8d51fc975d4
source_summary_hash: efd92d51f62b8cfaceaec0a1565174479a74c6952d0a192577d5ca454a3e4d78
generated_at: '2026-12-04T12:18:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: only the permission dialog or a host's callback can then approve the
  ask
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:19:49+00:00'
  input_hash: 3135f7d0269547162b31550508836082052d92c055cda74da7f3a8de6b68cfb2
---

# Claude Code mods can now let read-only tool calls through and ask a person about the rest

Claude Code mods added a change: the tool.check event now includes an e.isReadOnly flag identifying tool-reported read-only calls, so hooks can allow read-only calls directly and ask about the rest. Answers can carry decider: "person", meaning only the permission dialog or a host's callback can approve the ask; if no one can be asked, the call is rejected with the mod's reason. The settings.read hook can now receive each settings layer and rewrite the merged settings, letting managed mods cap organizational settings; when an earlier-running plugin skips a mod hook, the transcript notes the event and plugin name.

## Practical use

Helps mods developers build finer-grained permission automation: no prompts for read-only calls, forced human decisions for sensitive calls, and using managed mods to limit how organizational settings can be overridden.

## Evidence and limitations

Based on official changelog descriptions, covering only the behavior and interfaces as introduced at the time, without usage examples or compatibility details.

[Source](https://claude.com/changelog/claude-code-mods-read-only-check)
