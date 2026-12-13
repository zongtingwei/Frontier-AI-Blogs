---
article_id: a6c92f94a0af49f7360a
source_content_hash: 7a4d39db24bd84e9eaf75326355303dfec71b403020814a7eb4ae382aa3f7a72
source_summary_hash: e4c73bfd4cd0f117fdd235d5d72f20aa7068af995b195f18159b44d781bd0f4b
generated_at: '2026-12-13T12:42:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our most intelligent model to date and the first hybrid reasoning model
  on the market
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:07+00:00'
  input_hash: 2fb65cb82b23a0395be3cb407ee36b83a68d00f49195fec08f09f39f277f1142
---

# Claude 3.7 Sonnet and Claude Code

Anthropic announced Claude 3.7 Sonnet, described at the time as the first hybrid reasoning model on the market, which can switch between standard mode and extended thinking mode; API users can control thinking duration via a thinking budget of up to 128K output tokens, at $3 per million input tokens and $15 per million output tokens. The company reported 63.7% on SWE-bench Verified with a minimal scaffold (489-task subset) and 70.3% with a high-compute scaffold, and launched Claude Code, a command-line agentic coding tool, as a limited research preview. Anthropic also claimed a 45% reduction in unnecessary refusals compared with the previous model.

## Practical use

Readers can learn the hybrid reasoning design, thinking budget control, pricing and platform availability, plus the SWE-bench and TAU-bench scaffold details and the list of 11 test cases excluded due to infrastructure failures, useful for reproducing or comparing evaluation setups.

## Evidence and limitations

Performance figures and customer quotes are Anthropic-reported or early tester feedback, and the high SWE-bench score relies on additional compute such as parallel sampling and a scoring model. Claude Code was a limited research preview at the time, so its described functionality reflects only the launch state.

[Source](https://www.anthropic.com/news/claude-3-7-sonnet)
