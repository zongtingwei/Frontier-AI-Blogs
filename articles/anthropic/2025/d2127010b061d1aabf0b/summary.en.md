---
article_id: d2127010b061d1aabf0b
source_content_hash: f56a45e4a8bf692d15dfdf73fc236c9035d817899d94aed32dc69c62e87fcc86
source_summary_hash: 2262fdf23d5ff295fa8e4f930d8a4ca76b8031c048d8f2fd5fff8149bcf7678f
generated_at: '2026-11-13T10:56:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The reasoning Claude performs with the “think” tool is less comprehensive
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:15+00:00'
  input_hash: 680dedaa4f18af664479b7cb7e6cd0a4598c72b7a5986748513cbb01888e46df
---

# The "think" tool: Enabling Claude to stop and think in complex tool use situations

The article examines adding a "think" tool to Claude 3.7 Sonnet so it can, during multi-step tool use, analyze new information, check rules, and decide next actions. In Anthropic's official τ-bench evaluation, the airline domain's single-attempt success metric rose from 0.370 to 0.570 when the tool was combined with an optimized prompt, while the retail domain rose from 0.783 to 0.812 with just the tool added. A later update to the page notes that extended thinking has since improved, and recommends using that feature for most scenarios.

## Practical use

Offers a design reference for giving agents a way to check information and rules between actions, and explains that consistency should be measured with pass^k (all trials succeeding) rather than pass@k (at least one success).

## Evidence and limitations

Gains depend on model, domain, and prompt setup, and the tool adds prompt and output tokens; the original text found no benefit from simple instructions or non-sequential calls, and the page's updated guidance means the historical "think" approach should not be taken at face value.

[Source](https://www.anthropic.com/research/claude-think-tool)
