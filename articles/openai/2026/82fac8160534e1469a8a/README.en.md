# 15 Lessons Learned Building ChatGPT Apps

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-04

The Alpic team distilled 15 development lessons from building two dozen ChatGPT Apps with the Apps SDK over three months, spanning travel, retail, and SaaS. Key points include resolving the 'context asymmetry' between users, UI, and the model (e.g., using the _meta field so only components see sensitive data, and setWidgetState or data-llm attributes to inform the model of UI state); abandoning lazy loading in favor of front-loading large data in the initial tool response; handling double-nested iframe security restrictions with CSP domain whitelists and tool annotations; and language-first filtering and file input interactions. The team also packaged these patterns into the open-source Skybridge framework and a Codex Skill.

## Practical use

Provides actionable guidance for teams building ChatGPT Apps with the OpenAI Apps SDK: how to allocate data visible to the model versus components, design UI for the three display modes, configure CSP and widget flags to pass review, and speed up iteration with Skybridge's Vite plugin offering hot reload, a local simulator, and React hooks.

## Evidence and limitations

The lessons come from Alpic's own project practice building roughly two dozen apps in three months, not official specifications. The Apps SDK is still evolving rapidly (the article mentions changes like widget origin migration), so some API and configuration details may become outdated.

[Source](https://developers.openai.com/blog/15-lessons-building-chatgpt-apps)
