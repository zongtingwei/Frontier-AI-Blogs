# Building frontend UIs with Codex and Figma

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-02-26

The article describes a two-way workflow, at the time, connecting Codex to design canvases via the Figma MCP server: linked Figma selections supply layout, style, and component context for code generation, while running interfaces (local or on public servers) can be captured to generate editable Figma frames. Teams can then adjust components, variables, layout, and interactions on the canvas and hand design context back to Codex, forming a design-implementation iteration loop.

## Practical use

Provides concrete paths from design to code and from a running interface back to design files, useful for reusing existing design systems, comparing interface options, and organizing design-development collaboration.

## Evidence and limitations

It is a feature and workflow tutorial with no controlled tests of interface reproduction accuracy, code quality, or efficiency. Interface capture requires a running application, and the article does not demonstrate that the round trip syncs all interactions and implementation details automatically or losslessly.

[Source](https://developers.openai.com/blog/building-frontend-uis-with-codex-and-figma)
