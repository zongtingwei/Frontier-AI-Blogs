# Gemini Robotics 1.5 Uses Two Models for Robot Planning and Action

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-25

The blog introduces two cooperating models: Gemini Robotics-ER 1.5 handles spatial reasoning, tool use, and multi-step planning, while Gemini Robotics 1.5 converts vision and instructions into motor commands, reasons in natural language before acting, and transfers motions across robot embodiments. DeepMind reported state-of-the-art aggregate results for ER on 15 academic benchmarks and internal evaluations, demonstrated transfer among ALOHA 2, Apollo, and Franka, and released an upgraded ASIMOV semantic-safety benchmark.

## Practical use

The work offers a concrete architecture for separating high-level reasoning from low-level VLA execution, decomposing long tasks, transferring skills across embodiments, and evaluating semantic safety.

## Evidence and limitations

Performance and transfer evidence comes primarily from official benchmarks and demonstrations and does not establish general real-world success rates or safety. At publication, ER 1.5 was available through the Gemini API, while Robotics 1.5 was limited to select partners; functions such as collision avoidance still relied on onboard safety subsystems.

[Source](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world)
