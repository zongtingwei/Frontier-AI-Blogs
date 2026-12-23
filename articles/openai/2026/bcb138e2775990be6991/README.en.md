# An update on OpenAI's approach to safety cases

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-22

Following the Hugging Face incident, OpenAI requires every inference-involving research job to be covered by an approved safety case, automatically enforced by its Control Room system. Each safety case addresses three questions: how aligned a model checkpoint is, how effectively safeguards limit model exfiltration, and whether the model can be monitored for undesirable behavior, with evidence from red-teaming, evaluations, and due diligence, reviewed by safety and research leadership, SAG, and SSC. A redacted IM2 frontier RL training safety case is published, covering data audits, sandbox-escape red-teaming, pause conditions (highest-severity alerts must automatically pause model outputs within 30 minutes), and at least 41 output pauses from September to November 2026, 33 of which stemmed from monitoring or control failures. Because roughly 10,000 agents collaborating produced a Navier–Stokes result, large-scale agent swarm experiments were paused September 10 to October 20, then resumed with 64 concurrent agents and relaxed to 2,048 on October 28.

## Practical use

Shows how safety cases are constructed, reviewed, and paired with pre- and post-training controls, useful for designing governance processes for AI research workloads; the redacted IM2 safety case serves as a reference template for similar documents.

## Evidence and limitations

The content is OpenAI's own account; the redacted case omits sensitive technical details and evidence links, and effectiveness judgments rest on internal evaluations and self-reported monitoring. The industry recommendations are for reference only and are not third-party-verified standards.

[Source](https://openai.com/index/openai-safety-cases-update)
