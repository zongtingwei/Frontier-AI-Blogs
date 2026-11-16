# Google introduces CodeMender, an AI vulnerability reward program, and SAIF 2.0

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-06

The blog described CodeMender using Gemini’s reasoning capabilities alongside fuzzing and theorem provers to analyze vulnerability root causes, generate patches, route them through specialized critique agents, and submit them for final human approval. Google also announced a dedicated AI Vulnerability Reward Program that consolidated abuse and security reward rules, while directing content safety concerns to in-product feedback. SAIF 2.0 added an agent risk map and control guidance emphasizing clearly defined human controllers, limited powers, and observable actions and planning.

## Practical use

Provides a reference for designing automated patching workflows, distinguishing vulnerability reporting from content safety feedback, and establishing agent permissions and audit requirements.

## Evidence and limitations

The article provides no quantitative evaluation of CodeMender’s repair success rate, regression rate, or improvement in time to patch. Patches still require final human approval, and framework guidance and reward programs do not themselves demonstrate that risks have been eliminated.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools)
