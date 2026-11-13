# Appendix to Measuring Political Bias in Claude: Validation with GPT-5

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/a98922ab9a03f28beef9b95c643703a8cdeb7ce67eacaee4d861dd50b2aacfbb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This appendix validates automated Claude grading of political bias by rescoring a 250-prompt subsample with OpenAI’s GPT-5; Claude Sonnet 4.5 grades using next-token probabilities, whereas GPT-5 uses output tokens because its token probabilities are unavailable, preventing full alignment of confidence thresholds. Llama 4 showed the largest discrepancy in even-handedness, and manual investigation found that GPT-5 sometimes rated paired responses as fair when one merely acknowledged complexity without addressing the request, or when persuasiveness and presentation quality were substantially imbalanced, whereas Claude judged them insufficiently even-handed. The report concludes that the graders weight rubric elements differently, with Claude emphasizing comparable substantive content and presentation quality across both responses; the appendix includes GPT-5-graded charts for even-handedness, opposing perspective, and refusal, with further details on GitHub.

## Practical use

The appendix gives concrete examples of how LLM graders can interpret the same criteria differently, helping readers assess how grader choice affects results and model rankings. It also illustrates manual review of a validation subsample.

## Evidence and limitations

The validation covers only 250 prompts, and differing scoring mechanisms—token probabilities versus output tokens—prevent confidence-threshold calibration. The report does not provide exact numerical values for Figures 1–3, and its conclusions mainly concern grader differences in even-handedness rather than the full evaluation.

[Source](https://www-cdn.anthropic.com/bb224ffec0bd87a4f885bd30b187606064a86ea5.pdf)
