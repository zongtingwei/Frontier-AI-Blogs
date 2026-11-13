# Capability Evaluation and Hazard Analysis for Code-Generating Large Language Models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/f9e548108eb6bae842ec105c550e0d346e0e84803f989d702f6bceebd13c9be9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-07-25

Using the Codex model and API available at the time, the report proposes evaluating capabilities before analyzing hazards, assessing variable dependencies, temporal reasoning, concurrency, nondeterminism, information-flow constraints, and automated architecture design across different levels of abstraction and complexity in natural-language requirements, rather than judging only code correctness or complexity. Qualitative evaluations found that Codex handled relationships among two or three variables, familiar narrow tasks, and machine-learning boilerplate reasonably well, but struggled with four or more variables, unfamiliar complex requirements, and cross-module architecture; tested concurrency outputs failed to satisfy fairness, atomicity, or synchronization requirements, and outputs could contain syntax errors and undefined objects. The report combines four severity levels and five likelihood levels into a risk index covering bias, insecure code, overreliance, legal liability, and economic and environmental impacts, proposes documentation, access restrictions, output filtering, code analysis, data governance, and long-term model improvements, and emphasizes that expert judgment, prompts, and training distributions affect assessments, mitigation effectiveness remains unverified, and specific applications require ongoing monitoring.

## Practical use

The framework can inform code-model evaluations beyond single-function correctness and help safety, engineering, policy, and legal teams build risk registers. Linking capability gaps to potential harms, controls, and verification requirements can support deployment reviews.

## Evidence and limitations

The findings concern the Codex version studied, not later models, and the capability assessment consists mainly of qualitative observations without generalizable statistical success rates. The hazard list is not exhaustive, quantitative evidence for likelihoods and control effectiveness is limited, and illustrative risk indices are neither validated real-world incident probabilities nor safety guarantees.

[Source](https://arxiv.org/pdf/2207.14157)
