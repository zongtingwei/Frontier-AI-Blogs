# Measuring how AI agents handle everyday wet-lab science

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

OpenAI and Ligo released BioBasicsBench, which uses 100 real experimental tasks to evaluate how well models interpret gels, microscopy images, sequencing files, and experimental controls. The article reports that GPT-6 Astra at the xhigh setting earned an average of 66.7% of available points; this is an average score computed under the grading rules, not an experimental success rate.

## Practical use

Its design, which includes spotting incorrect controls and acknowledging insufficient evidence, can serve as a reference for building reliability tests for biology research assistants.

## Evidence and limitations

The benchmark uses experiment-generated data but tests models' data interpretation, and the authors show failures such as wrong colony selection, counting bias, and ignoring contradictory evidence. This does not establish that models can independently make reliable experimental judgments.

[Source](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science)
