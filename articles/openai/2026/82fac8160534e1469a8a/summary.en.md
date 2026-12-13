---
article_id: 82fac8160534e1469a8a
source_content_hash: 835eebd6ae48ec038f7f1c33c9bf30b2453e9d1f530fd1d88c0b7020a11c77f3
source_summary_hash: a051acee9e010684e1e25820840bd2c97b96185870762f0bebc02ad79a5ad492
generated_at: '2026-12-13T12:41:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we developed two dozen ChatGPT Apps for both internal use and for our
  customers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:02+00:00'
  input_hash: d20ea52de9f2bff1ca1a5feec92dbf5921910e2fd5793736b1527c6945aa3cee
---

# 15 Lessons Learned Building ChatGPT Apps

The Alpic team distilled 15 development lessons from building two dozen ChatGPT Apps with the Apps SDK over three months, spanning travel, retail, and SaaS. Key points include resolving the 'context asymmetry' between users, UI, and the model (e.g., using the _meta field so only components see sensitive data, and setWidgetState or data-llm attributes to inform the model of UI state); abandoning lazy loading in favor of front-loading large data in the initial tool response; handling double-nested iframe security restrictions with CSP domain whitelists and tool annotations; and language-first filtering and file input interactions. The team also packaged these patterns into the open-source Skybridge framework and a Codex Skill.

## Practical use

Provides actionable guidance for teams building ChatGPT Apps with the OpenAI Apps SDK: how to allocate data visible to the model versus components, design UI for the three display modes, configure CSP and widget flags to pass review, and speed up iteration with Skybridge's Vite plugin offering hot reload, a local simulator, and React hooks.

## Evidence and limitations

The lessons come from Alpic's own project practice building roughly two dozen apps in three months, not official specifications. The Apps SDK is still evolving rapidly (the article mentions changes like widget origin migration), so some API and configuration details may become outdated.

[Source](https://developers.openai.com/blog/15-lessons-building-chatgpt-apps)
