---
article_id: 82fac8160534e1469a8a
source_content_hash: e3d0fa946f0bda0e5d4075d9380c71c89c0ef41ae24f2ebcad8b5093c06d8b7b
source_summary_hash: 52a184c7980bc3736a2041f56b5a962cae32b6ecd195cd9b74f603023cbbf974
generated_at: '2026-11-13T10:48:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: If the model doesn’t know what part of the UI the user is referring
  to
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 8c5ba70f3726d910be1312f0239ecbbd9fbaf78c3a053e95210c49097272a319
---

# 15 lessons learned building ChatGPT Apps

Drawing on three months building roughly two dozen ChatGPT Apps, Alpic summarizes how to allocate information and sync state between users, interfaces, and models. Topics include selective context sharing, data preloading, natural-language filtering, multiple display modes, file interaction, and CSP, tool visibility, and publishing configuration. The team also packaged hot reloading, a local simulator, mobile testing, and React abstractions into the open-source Skybridge framework and a Codex Skill.

## Practical use

Works as a design and troubleshooting checklist for embedded agent apps, targeting problems like the model not knowing the user's current UI state, resources being blocked after deployment, and slow test feedback.

## Evidence and limitations

These are lessons from a single team in the SDK environment at the time, without controlled performance comparisons. Practices such as preloading and reducing filter controls must be judged against an app's data volume, interaction needs, and visibility boundaries.

[Source](https://developers.openai.com/blog/15-lessons-building-chatgpt-apps)
