---
article_id: d2127010b061d1aabf0b
source_content_hash: 6a5b7f5e413fc7e7d4c5ea5c6ba1110387d831196fcdd39a49eba1b46f065b6c
source_summary_hash: 1c42cf85a69c48d3eae1bb6c763da23f199be23b5fcd7eaf5be5dcbcca39f61e
generated_at: '2026-12-13T12:42:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieved 0.570 on the pass^1 metric, compared to just 0.370 for the
  baseline
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:17+00:00'
  input_hash: 1b993dc48652f808ba419447f0fe622f2991f26328e0c9977adc70f6bf0f161b
---

# The "think" tool: Enabling Claude to stop and think in complex tool use situations

Anthropic's blog introduces the "think" tool for Claude, which inserts a dedicated thinking step during response generation to check whether needed information is complete in long tool-call chains and policy-heavy environments. On τ-bench's airline domain, the tool with an optimized prompt achieved pass^1 of 0.570 versus a 0.370 baseline (a 54% relative improvement); in the retail domain it was 0.812 versus 0.783. In SWE-bench experiments it delivered an average 1.6% improvement (Welch's t-test p < .001), and at the time the blog recommended preferring extended thinking for most use cases.

## Practical use

Developers can learn the tool's appropriate use cases (analyzing tool outputs, policy compliance, sequential decision-making) versus unsuitable ones (non-sequential calls, simple instruction following), plus implementation practices such as putting complex instructions in the system prompt with domain-specific examples.

## Evidence and limitations

The data come from τ-bench and SWE-bench evaluations and the company's self-reported experiments, and apply to complex sequential tool calling; the SWE-bench experiments had asymmetric sample sizes (n=30 vs n=144). Conclusions are based on Claude 3.7 Sonnet, and the blog already recommended using extended thinking instead for most situations.

[Source](https://www.anthropic.com/research/claude-think-tool)
