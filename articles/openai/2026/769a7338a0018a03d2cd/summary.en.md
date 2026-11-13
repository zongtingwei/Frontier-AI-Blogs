---
article_id: 769a7338a0018a03d2cd
source_content_hash: 4a16dfc0b131a42c8b6a6c7a8b9823ebd3244619584057c635deb2ee223a2a91
source_summary_hash: ca99c86d92cc7f49c50a5ae1d58a824fa95c7fb1572988ebb4b8a81c23f50f2f
generated_at: '2026-11-13T10:48:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you can generate Figma design files from Codex using the Figma MCP
  server.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: 94acfe2ef81c262ad58a30edbf2697c1b46e65ccfbdcf07895cff1715a0dece9
---

# Building frontend UIs with Codex and Figma

The article describes a two-way workflow, at the time, connecting Codex to design canvases via the Figma MCP server: linked Figma selections supply layout, style, and component context for code generation, while running interfaces (local or on public servers) can be captured to generate editable Figma frames. Teams can then adjust components, variables, layout, and interactions on the canvas and hand design context back to Codex, forming a design-implementation iteration loop.

## Practical use

Provides concrete paths from design to code and from a running interface back to design files, useful for reusing existing design systems, comparing interface options, and organizing design-development collaboration.

## Evidence and limitations

It is a feature and workflow tutorial with no controlled tests of interface reproduction accuracy, code quality, or efficiency. Interface capture requires a running application, and the article does not demonstrate that the round trip syncs all interactions and implementation details automatically or losslessly.

[Source](https://developers.openai.com/blog/building-frontend-uis-with-codex-and-figma)
