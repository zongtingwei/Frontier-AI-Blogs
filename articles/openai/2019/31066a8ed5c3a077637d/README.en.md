# GPT-2: 1.5B Release

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-05

OpenAI released the final and largest 1.5B-parameter version of GPT-2 under its staged release plan, with code and model weights to help detect GPT-2 output. A Cornell survey found the 1.5B model's text credibility rated 6.91/10, slightly above the 774M (6.72) and 355M (6.07) models, and Middlebury CTEC found extremist groups could fine-tune the model to generate propaganda across four ideological positions (white supremacy, Marxism, jihadist Islamism, anarchism). OpenAI's own detection model caught about 95% of 1.5B-generated text but was deemed insufficient on its own, requiring metadata, human judgment, and public education; no clear misuse evidence was seen at the time, and OpenAI released a model card and preliminary qualitative assessments of gender, race, and religion bias.

## Practical use

Useful for understanding the release decision rationale, the capabilities and limits of the detection model, and concrete responsible-release practices like model cards and bias assessments; the detection model and output dataset are hosted on GitHub for synthetic-text detection research.

## Evidence and limitations

Credibility scores come from the Cornell partner survey, the ~95% detection rate is self-reported, and OpenAI explicitly judged it insufficient for standalone detection. The misuse conclusion reflects observations at the time ('no strong evidence'), the bias probing is a non-comprehensive in-house qualitative assessment, and the model card is based on Mitchell et al.'s Model Cards paper.

[Source](https://openai.com/index/gpt-2-1-5b-release)
