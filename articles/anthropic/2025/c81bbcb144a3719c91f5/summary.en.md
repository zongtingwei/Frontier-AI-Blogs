---
article_id: c81bbcb144a3719c91f5
source_content_hash: f00be0ef8bf3a4c22cf1d095c8aa64ddbb48f85e69fbf2d0d2eb1d14dfe7c2b4
source_summary_hash: 815c6af79bf0d24c56b768d4a24a0b328e6a27b9a57a06df5fb908f512d21709
generated_at: '2026-12-13T12:41:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Average usage dropped from 43,588 to 27,297 tokens, a 37% reduction
  on complex research tasks.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:13+00:00'
  input_hash: 1a78f406dc4344af776d208b81348ce9eea4af7c055897a9ebf3d2cd43bf14b5
---

# Introducing Advanced Tool Use on the Claude Developer Platform

Anthropic announced three beta features on the Claude Developer Platform. Tool Search Tool lets Claude search tool definitions on demand, reducing context usage in an official example from about 72K to 8.7K tokens with 50+ tools; Programmatic Tool Calling lets Claude orchestrate multiple tool calls in Python within a sandboxed code-execution environment, with only final results entering context, and Anthropic reports average token usage on complex research tasks dropping from 43,588 to 27,297; Tool Use Examples lets developers attach example calls to tool definitions, with Anthropic reporting accuracy on complex parameter handling rising from 72% to 90%.

## Practical use

Readers can learn how to enable the features and when to use each: Tool Search Tool when tool definitions exceed 10K tokens or the tool library is large; Programmatic Tool Calling for multi-step dependent calls and large data aggregation; Tool Use Examples for complex parameter structures with many optional parameters. The post also offers tiered usage and configuration guidance.

## Evidence and limitations

All figures come from Anthropic's internal tests and self-reported evaluations, with no third-party replication; the features were beta at launch and require adding a beta header, and actual results vary by task and tool library.

[Source](https://www.anthropic.com/research/advanced-tool-use)
