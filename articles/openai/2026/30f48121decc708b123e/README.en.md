# Previewing GPT-5.6 Sol: a next-generation model

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-26

OpenAI's blog previews the GPT-5.6 series: flagship model Sol, balanced model Terra (2x cheaper than GPT-5.5), and low-cost model Luna, with API and Codex access limited to a small set of trusted partners during preview. Sol introduces a max reasoning tier and a subagent-based ultra mode, with gains on benchmarks including Terminal-Bench 2.1, GeneBench v1, ExploitBench, and ExploitGym, but it does not reach the Cyber Critical threshold of the Preparedness Framework. The post also describes a layered safety stack (training-time constraints, real-time classifiers, account-level review), over 700,000 A100-equivalent GPU hours of automated red-teaming, pricing (Sol at $5/$30 per million tokens, among others), and a deployment plan with up to 750 tokens/second on Cerebras.

## Practical use

Readers can learn the positioning, pricing, and cache billing rules of the three GPT-5.6 tiers, plus the access scope and limits of the preview phase. Developers interested in safety evaluation and defenses can see how each layer (layered blocking, automated and expert red-teaming) operates and what preview-period blocks and latency to expect.

## Evidence and limitations

Benchmark results are OpenAI's self-reported figures, and some latency and cost estimates come from offline simulation, so real-world performance may differ substantially. OpenAI states benchmarks cannot cover all use cases, preview defenses may falsely block legitimate dual-use security work, general availability timing is undetermined, and reported safety performance still needs validation during the preview.

[Source](https://openai.com/index/previewing-gpt-5-6-sol)
