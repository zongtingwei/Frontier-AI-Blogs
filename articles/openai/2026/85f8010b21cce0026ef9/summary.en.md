---
article_id: 85f8010b21cce0026ef9
source_content_hash: 6840359fe3f878e67e7b635ca7eec1f97d4a3a820aaaf297439623845c985b5c
source_summary_hash: f2202eee1b6f75e260182ac7973d9c4dc47795ba25d99b7afbfb9103317d05d1
generated_at: '2026-11-13T10:49:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: With the JetBrains MCP, Codex can discover and run these configurations
  on demand.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: 2aca6de071e8738abe8d5d0c6eb0d982ffb1d82934981921f9eb7d37fa65e89e
---

# Supercharging Codex with JetBrains MCP at Skyscanner

Skyscanner developers connected Codex CLI to the JetBrains MCP so it can read IDE inspection results and invoke existing test, formatting, and lint configurations. Using a wrongly generated Databricks Java SDK exception constructor as an example, they show Codex getting fast compile-error feedback from file problem inspections; the author argues this integration cuts manual copy-pasting of errors and repeated prompting, fitting repair into existing developer workflows.

## Practical use

Offers a concrete approach for wiring coding assistants into IDE diagnostics and run configurations, shortening the feedback loop between code generation, issue discovery, and fix verification.

## Evidence and limitations

The evidence is mainly the author's practical observations and a single error case, with no quantitative controlled experiments. Effectiveness depends on IDE inspection capability and preconfigured tools, and correctness or passing tests are not guaranteed for all changes.

[Source](https://developers.openai.com/blog/skyscanner-codex-jetbrains-mcp)
