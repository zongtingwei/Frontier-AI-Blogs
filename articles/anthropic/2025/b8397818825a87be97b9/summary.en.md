---
article_id: b8397818825a87be97b9
source_content_hash: 5c9886ec71113826d837293feb6a58aa18782d4702370f578d814ea1153cdafd
source_summary_hash: bf29d2168fd36ecff3629da41a9d0a24733e79ef2b0b5c4bbf9cc2688e268e4b
generated_at: '2026-12-30T03:12:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: most of the advice in this post came from repeatedly optimizing our
  internal tool implementations with Claude Code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-30T03:13:13+00:00'
  input_hash: 626f1f9939fbdea4834fd530ac8009730b988107b7908cd025d2fe0122e95378
---

# Writing effective tools for agents — with agents

Anthropic describes its methodology for writing tools for agent systems like MCP: build a quick prototype and test it in Claude Code or Claude Desktop, generate evaluation tasks from real-world use cases (with verifiable responses and optionally expected tool calls), run evaluations programmatically via a simple agentic loop while collecting metrics such as accuracy, runtime, call counts, token usage, and errors, then feed the evaluation logs to Claude Code for batch analysis and tool improvement. The company reports the principles summarized—choosing the right tools, namespace grouping, returning meaningful context, token-efficiency optimization, and prompt-engineering tool descriptions—were validated on held-out test sets from internal workspace evaluations.

## Practical use

Offers MCP server and API tool developers an evaluation-driven workflow and concrete design rules for diagnosing tool-call errors, reducing context waste, and improving agent task completion.

## Evidence and limitations

Findings come from Anthropic's internal workflow evaluations, and results vary by LLM, task, and naming conventions. The blog notes naming schemes and response structures should be chosen based on each team's own evaluations, and parameters like token limits may shift as models are updated.

[Source](https://www.anthropic.com/research/writing-tools-for-agents)
