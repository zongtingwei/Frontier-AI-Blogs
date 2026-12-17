# Introducing Lockdown Mode and Elevated Risk labels in ChatGPT

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-13

OpenAI announced two prompt-injection protections for ChatGPT: an optional Lockdown Mode security setting and Elevated Risk labels in ChatGPT, ChatGPT Atlas, and Codex. When enabled, Lockdown Mode restricts or disables features such as web access, image responses, Deep Research, Agent Mode, Canvas web browsing, live connectors, and file downloads, and web browsing is limited to cached content to reduce data-exfiltration risk; enterprise admins can enable it per role in Workspace Settings while keeping app-level fine-grained controls. A June 2026 update notes the mode has rolled out to personal accounts and self-serve ChatGPT Business accounts.

## Practical use

Helps security-conscious users and admins understand the specific feature trade-offs of Lockdown Mode and how to enable it (individuals via Settings > Security; enterprise admins by creating new roles in Workspace Settings), plus how Elevated Risk labels flag risks of web-connected features, supporting configuration decisions between security and functionality.

## Evidence and limitations

The content is an official OpenAI product description of its own security measures, with no third-party security validation or attack success-rate data. Lockdown Mode sacrifices some functionality and is not necessary for most ordinary users; applicability is limited to the account versions and feature list stated in the article.

[Source](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt)
