---
article_id: 4346a676d698d15a2edc
source_content_hash: 43150a96d1d4c8e210a4b7183575667de5f37165d84b09a40e9a6e42b44a85ed
source_summary_hash: 80f236a8c8f4aa28b3e9db220037f2e8ffa9a9c1da81ca2091dc134c9a2c46d8
generated_at: '2026-12-04T02:21:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: mid-conversation system instruction and tool changes are available
  in preview in the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:22:47+00:00'
  input_hash: be37fd3038317d155d2177adcd093b7b708b5463f4aa0bf607e2fd91a1cb3374
---

# Introducing mid-conversation instructions in the Gemini API

The Gemini API's Interactions API, in public preview, supports a system_input step sent mid-conversation that carries new rules at the same priority as top-level system instructions, plus per-turn tool updates via added_tools/removed_tools, without rewriting instructions or breaking prompt caching. Developers must keep the top-level system_instruction and tools list unchanged, insert system_input before a user_input, and conflicting later instructions take precedence. Each turn allows one system_input, and tool updates currently support only function tools, not MCP server tools.

## Practical use

Helps developers building long-conversation agents change permissions, rules, and available tools mid-session while reusing the cache to reduce cost and latency. Python code examples show concrete instruction injection and tool add/remove usage for session-level permission switching, operational state changes, and on-demand loading of large tool catalogs.

## Evidence and limitations

The feature is in public preview (v1beta endpoint, all Gemini 4 models), and Gemini Enterprise Agent Platform support was not yet available at the time. system_input and tool updates are only orchestration controls—the application backend must still authorize every function call, and untrusted external or end-user content should not be written into system_input.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates)
