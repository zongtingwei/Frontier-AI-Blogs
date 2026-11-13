# Supercharging Codex with JetBrains MCP at Skyscanner

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-11

Skyscanner developers connected Codex CLI to the JetBrains MCP so it can read IDE inspection results and invoke existing test, formatting, and lint configurations. Using a wrongly generated Databricks Java SDK exception constructor as an example, they show Codex getting fast compile-error feedback from file problem inspections; the author argues this integration cuts manual copy-pasting of errors and repeated prompting, fitting repair into existing developer workflows.

## Practical use

Offers a concrete approach for wiring coding assistants into IDE diagnostics and run configurations, shortening the feedback loop between code generation, issue discovery, and fix verification.

## Evidence and limitations

The evidence is mainly the author's practical observations and a single error case, with no quantitative controlled experiments. Effectiveness depends on IDE inspection capability and preconfigured tools, and correctness or passing tests are not guaranteed for all changes.

[Source](https://developers.openai.com/blog/skyscanner-codex-jetbrains-mcp)
