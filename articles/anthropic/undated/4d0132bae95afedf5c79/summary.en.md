---
article_id: 4d0132bae95afedf5c79
source_content_hash: 4896ff230f0df341544101531f70cbd74ae42972996c5fdf546901abaab8636a
source_summary_hash: 0ad5019d384eb8c6b6e05836f980a81a9f8f23ded7480a3e8e723701ee070fc7
generated_at: '2026-12-13T12:43:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: eSentire is a managed detection and response (MDR) provider that protects
  millions of endpoints
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:35+00:00'
  input_hash: fce355723ef16eef7089e6daff014c3e96273223b6fbaeebe5e8127af40a7022
---

# How eSentire runs expert-level threat investigations at scale with Claude

The blog describes how MDR provider eSentire's Atlas platform runs Claude Opus 4.6 via Amazon Bedrock and the Agent SDK, using a multi-agent architecture to automate threat investigations that average 44 tool calls each, correlating signals across endpoint, identity, network, and cloud telemetry. Company-reported 12-month production figures include 120,000+ autonomous investigations, 99.96% of ransomware contained before file encryption, over 90% agreement with senior SOC analyst verdicts (based on 500+ adjudicated samples), a 41% increase in confirmed attacks detected per customer, and an 11% drop in total alert volume. Senior analysts still review every critical finding and retain responsibility for containment decisions and remediation strategy.

## Practical use

Shows how to deploy agentic investigation in real security operations, including multi-agent workflow design, expert-aligned continuous production evaluation, and evaluating security LLMs on realistic open-ended scenarios instead of saturated benchmarks.

## Evidence and limitations

The data are eSentire's self-reported results from its specific production environment, not independently verified; the analyst agreement rate is based on sampled adjudications, and metrics like containment rate and detection lift depend on internal definitions and may not replicate across all deployments.

[Source](https://claude.com/customers/esentire)
