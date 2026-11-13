# 15 lessons learned building ChatGPT Apps

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-04

Drawing on three months building roughly two dozen ChatGPT Apps, Alpic summarizes how to allocate information and sync state between users, interfaces, and models. Topics include selective context sharing, data preloading, natural-language filtering, multiple display modes, file interaction, and CSP, tool visibility, and publishing configuration. The team also packaged hot reloading, a local simulator, mobile testing, and React abstractions into the open-source Skybridge framework and a Codex Skill.

## Practical use

Works as a design and troubleshooting checklist for embedded agent apps, targeting problems like the model not knowing the user's current UI state, resources being blocked after deployment, and slow test feedback.

## Evidence and limitations

These are lessons from a single team in the SDK environment at the time, without controlled performance comparisons. Practices such as preloading and reducing filter controls must be judged against an app's data volume, interaction needs, and visibility boundaries.

[Source](https://developers.openai.com/blog/15-lessons-building-chatgpt-apps)
