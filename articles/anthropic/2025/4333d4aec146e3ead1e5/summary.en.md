---
article_id: 4333d4aec146e3ead1e5
source_content_hash: 04de3d1d82a1c6decaf96a11d1d397deb111eae1b8d374b00c58d273a50f2916
source_summary_hash: 31daff56220bd44b6a7c5fe1526793ddd2bb95cd0f3ee55648725bb1fe78a1f1
generated_at: '2026-12-13T12:41:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Opus 4.1 and Claude Sonnet 4.5 had scores of 95% and 94%, respectively,
  on the even-handedness measure.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:27+00:00'
  input_hash: 8cb59ad6dd46deb91a03456c038214156e6c5838413ff43b2c06749c972bf469
---

# Measuring political bias in Claude

Anthropic describes its training and evaluation approach to political even-handedness in Claude, shaping behavior via system prompts and reinforcement-learning-based character training, and automating its earlier Paired Prompts human evaluation. The automated benchmark uses 1,350 prompt pairs spanning 150 topics and 9 task types to test six models, with Claude Sonnet 4.5 as the automated grader. Claude Opus 4.1 (95%) and Sonnet 4.5 (94%) scored close to Gemini 2.5 Pro (97%) and Grok 4 (96%), above GPT-5 (89%) and Llama 4 (66%); the evaluation is open-sourced.

## Practical use

Shows the concrete methodology for evaluating political bias in LLMs (Paired Prompts' three criteria: even-handedness, presentation of opposing views, refusal rates), cross-model comparison data, and real examples of character training. The evaluation code and dataset are open-sourced for reproduction or improvement.

## Evidence and limitations

Findings are based on Anthropic's own methodology and self-reported results, cover mainly current US political discourse, and test only single-turn interactions. Differences in model configurations and system prompts may affect comparability, other grader models could yield different scores, and since political bias has no agreed definition, alternative measurement approaches may produce different results.

[Source](https://www.anthropic.com/research/political-even-handedness)
