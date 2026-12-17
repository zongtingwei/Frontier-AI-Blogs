# From hard refusals to safe-completions: toward output-centric safety training

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-07

OpenAI introduced a safe-completion training method in GPT-5 that shifts safety training from setting refusal boundaries based on user input toward focusing on the safety of model outputs. It uses two training parameters: a safety constraint that penalizes responses violating safety policies more heavily as severity increases, and helpfulness maximization that rewards safe responses aligned with user goals or provides informative refusals with safe alternative suggestions. Official reports state that compared with refusal-based training, the method improves both safety and helpfulness on dual-use questions (e.g., fireworks, biology, and cybersecurity) and produces lower severity when errors occur.

## Practical use

Helps readers understand the shift in handling dual-use prompts: from input-level binary refusal to output-level safety control, useful for comparing behavioral differences between safety training approaches (refusal vs. safe-completion).

## Evidence and limitations

Data come from OpenAI's own comparative report (GPT-5 Thinking vs. OpenAI o3), including production model comparisons and controlled experiments, all self-reported; the blog gives no specific scoring numbers and does not cover all risk areas.

[Source](https://openai.com/index/gpt-5-safe-completions)
