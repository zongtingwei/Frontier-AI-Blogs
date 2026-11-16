# Towards Multi-Method Evaluation of AI in Health: Integrating Benchmarks, Autoraters, and Expert Evaluation

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a97e7930d65dc33a2cdf235b2402bbf8a6ef25cf6a53bd4bc46922528a768f83.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes a structured multi-method framework for evaluating generative AI in health. It prioritizes evaluations around critical user journeys (e.g., consumers querying symptoms, clinicians using AI to draft discharge summaries) and organizes them across three lifecycle stages: foundation model development, product development, and post-deployment monitoring. It integrates three evaluation methods: closed-ended benchmarks (e.g., MedQA, PeruMedQA, MedHELM, MedAlign), which establish core medical knowledge baselines but lack real-world complexity and face data contamination risk; LLM-as-a-judge autoraters, which scale free-text evaluation with explicit rubrics and can test scenarios like multi-turn clarification questions but are subject to judge-model biases (verbosity preference, self-preference) and need expert-annotated validation; and expert human review, including multi-dimensional assessment (accuracy, safety, usefulness) and red-teaming of safety boundaries (e.g., eliciting regulated medical advice). Evaluation spans accuracy (medical consensus, factuality, groundedness, contextual accuracy), safety (harm severity and likelihood, critical omissions, risk disclosure, scope limits), and usefulness (health literacy, actionability, relevance). The report recommends clinicians and developers jointly design quantitative thresholds based on application risk, and notes inter-rater variability among expert reviewers (two physicians may diverge by 30-40% or more).

## Practical use

Offers developers, healthcare institutions, and regulators an actionable framework: selecting representative test data and metrics per user journey, matching evaluation methods to lifecycle stages, understanding benchmark limitations, and drawing on its designs for post-deployment monitoring (analogous to clinical FPPE/OPPE) and algorithmic governance feedback loops.

## Evidence and limitations

This is a methodological framework report without quantitative results for specific models; thresholds and rubrics per stage must be designed by users according to application risk. Autorater reliability depends on expert validation and has documented algorithmic biases; post-deployment monitoring is constrained by data silos, privacy, and organizational factors; most authors are Google employees who may hold Alphabet stock; and individual-level actionability assessment remains future work.

[Source](https://arxiv.org/pdf/2611.05127)
