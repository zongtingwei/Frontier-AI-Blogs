# FrontierScience: A New Benchmark for Evaluating AI Scientific Research Ability in Physics, Chemistry, and Biology

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-16

OpenAI introduces FrontierScience, a benchmark of over 700 text questions (160 in the gold set) covering physics, chemistry, and biology. The Olympiad track was written by 42 international medalists or national team coaches holding 109 medals total, with 100 short-answer questions; the Research track was designed by 45 PhD-level scientists and contains 60 multi-step research subtasks scored on 10-point rubrics, where a model needs at least 7/10 to be counted correct. In initial evaluations, GPT-5.2 scored 77% on Olympiad and 25% on Research, while Gemini 3 Pro scored 76% on Olympiad.

## Practical use

Shows the methodology and scoring architecture for evaluating expert-level scientific reasoning. Researchers can reproduce evaluations and compare models using the open-sourced 100 Olympiad gold-set questions and 60 Research gold-set questions, and use failure analysis to identify weaknesses in reasoning, logic, computation, and niche concepts.

## Evidence and limitations

Scoring is automated by a model (GPT-5) rather than expert human grading; tasks were filtered against OpenAI's internal models and may be biased against them; rubric-based scoring of long tasks is less objective than checking final answers. The benchmark does not cover generating genuinely novel hypotheses, multimodal inputs like video, or interaction with real experimental systems. The reported evaluation figures are officially self-reported.

[Source](https://openai.com/index/frontierscience)
