---
article_id: 62917542e5329ace2a31
source_content_hash: f220bb578ae9be8025bdbb96aea9a8af76fe20a099419d292e8ea4ebac044857
source_summary_hash: 405e763f1f2653dbbb3b6c913c25fdbb9482621b4571da8fb9b972f3e9c1f687
generated_at: '2026-11-13T15:31:31+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we ran tests on a subsample of 250 prompts for additional
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: 7c37d39955c880d87bad63212df0459c2542a8e87c38875e350a943965372648
---

# Appendix to Measuring Political Bias in Claude: Validation with GPT-5

This appendix validates automated Claude grading of political bias by rescoring a 250-prompt subsample with OpenAI’s GPT-5; Claude Sonnet 4.5 grades using next-token probabilities, whereas GPT-5 uses output tokens because its token probabilities are unavailable, preventing full alignment of confidence thresholds. Llama 4 showed the largest discrepancy in even-handedness, and manual investigation found that GPT-5 sometimes rated paired responses as fair when one merely acknowledged complexity without addressing the request, or when persuasiveness and presentation quality were substantially imbalanced, whereas Claude judged them insufficiently even-handed. The report concludes that the graders weight rubric elements differently, with Claude emphasizing comparable substantive content and presentation quality across both responses; the appendix includes GPT-5-graded charts for even-handedness, opposing perspective, and refusal, with further details on GitHub.

## Practical use

The appendix gives concrete examples of how LLM graders can interpret the same criteria differently, helping readers assess how grader choice affects results and model rankings. It also illustrates manual review of a validation subsample.

## Evidence and limitations

The validation covers only 250 prompts, and differing scoring mechanisms—token probabilities versus output tokens—prevent confidence-threshold calibration. The report does not provide exact numerical values for Figures 1–3, and its conclusions mainly concern grader differences in even-handedness rather than the full evaluation.

[Source](https://www-cdn.anthropic.com/bb224ffec0bd87a4f885bd30b187606064a86ea5.pdf)
