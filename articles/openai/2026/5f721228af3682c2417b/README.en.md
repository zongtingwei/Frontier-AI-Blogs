# Measuring how AI agents handle everyday wet-lab science

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-06

OpenAI and enzyme-design company Ligo jointly released BioBasicsBench, a benchmark of 100 routine wet-lab tasks drawn from scientists' real experiments, testing whether AI agents can interpret raw experimental data, spot errors, and judge whether evidence supports a conclusion. Tasks span five areas: protein methods, imaging and flow cytometry, quantitative analysis, nucleic acid methods, and molecular cloning, with quality control via internal Ligo scientists who did not write the tasks, external PhD-level wet-lab scientist reviewers, and a final internal review. At the xhigh reasoning setting, GPT-6 Astra averaged 66.7% and GPT-5.6 Sol 43.8%; the post also shows failure cases such as Astra ranking a hypothesis above its control, ignoring contradictory data, and overcounting colonies by roughly 12%.

## Practical use

Shows how everyday wet-lab analysis tasks can be systematically evaluated, how scores are allocated per expert rubrics, and current models' concrete weaknesses in image interpretation, control checking, and use of experimental context—useful for designing capability evaluations or judging the reliability limits of AI-assisted experimental data analysis.

## Evidence and limitations

Results are officially self-reported model evaluations (37 settings, 5 runs per task, 18,500 total results) reflecting benchmark performance only at publication time. The benchmark relies on Ligo-provided data and expert rubrics, so high scores do not mean the models make reliable judgments in real labs; the post covers no wet-lab validation or clinical outcomes, and error bars are 95% bootstrap confidence intervals across all tasks.

[Source](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science)
