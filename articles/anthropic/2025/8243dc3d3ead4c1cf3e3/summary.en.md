---
article_id: 8243dc3d3ead4c1cf3e3
source_content_hash: 25634e63f04f021cebb148be7ddd62c32219b11029dcb108bada99397aaad70d
source_summary_hash: 8713d7f0a39006de3599a0651709e7590e09f8465cdcd48050f17730ef5ba285
generated_at: '2026-12-13T12:42:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Using the equivalent compute of 256 independent samples, a learned
  scoring model, and a maximum 64k-token thinking budget
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:13+00:00'
  input_hash: 53bea63d235b538f502c61a543358d76d1bc20154e842030681325f077d12ba7
---

# Claude's extended thinking

The blog introduces Claude 3.7 Sonnet's extended thinking mode, which users can toggle or set a thinking budget for, letting the same model spend more compute on complex problems. Anthropic shows the visible thinking process for trust, alignment research, and observing reasoning, and reports capability gains over the previous model on the OSWorld computer-use benchmark and Pokémon Red tasks. On GPQA, parallel test-time compute scaling using 256 independent samples, a learned scoring model, and up to 64k thinking tokens reached 84.8% (96.5% on the physics subset); safety evaluations confirmed the ASL-2 standard, with CBRN controlled studies showing performance gains for model-assisted participants but critical failures in all attempts, and prompt injection defense rising from 74% to 88%.

## Practical use

Explains the practical use of extended thinking mode and thinking budgets, the role of visible chain-of-thought in trust verification and alignment research, and quantified effects of parallel test-time compute scaling on benchmarks like GPQA—useful for building agentic applications and evaluating thinking models.

## Evidence and limitations

The data are Anthropic's self-reported benchmark results, and the GPQA parallel scaling method is not yet available in deployed models. Anthropic states thinking-process faithfulness is limited—models often base decisions on factors not stated in the thinking—so chain-of-thought monitoring alone cannot establish model safety; the visible thinking is a research preview that may not be shown in future versions, and Pokémon/OSWorld performance does not directly equate to real-task capability.

[Source](https://www.anthropic.com/news/visible-extended-thinking)
