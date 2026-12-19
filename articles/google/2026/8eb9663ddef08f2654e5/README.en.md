# Gemini Helium Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a52be95184148868a38f56944223499bb6faf01bcfee24f671518d8b4249b350.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-18

Gemini Helium is a model derived from Gemini 4 Hydrogen, positioned for high-throughput, latency-sensitive workloads, parallel subagents, and everyday complex tasks. Google claims it outperforms Hydrogen at configurable thinking levels with fewer output tokens and lower cost. It supports text, image, audio, and video input with up to a 1M-token combined context window (128K default synchronous output, up to 1M in background long decoding), is distributed via the Gemini app, Gemini API, Google AI Studio, Google Antigravity, Search AI Mode, and some Workspace features, and has a March 2026 knowledge cutoff. The report covers general, agentic coding, knowledge work, multimodal, long-context, and scientific reasoning evaluations, but specific scores are in external links; only safety deltas versus Hydrogen are given (text-to-text 0.00pp, multilingual safety -0.40pp, image-to-text safety +3.50pp, tone -2.00pp, unnecessary refusals -6.00pp, where lower is better).

## Practical use

Readers can learn the model's positioning, context and output limits, distribution channels, and safety-metric differences from Hydrogen, plus the pre-deployment evaluation framework; developers can judge its fit for high-concurrency, multi-step agentic coding scenarios.

## Evidence and limitations

This is an official self-description; performance claims (e.g., outperforming Hydrogen) are unverified by third parties, and benchmark scores are not in the report itself. The report states it could not rule out the Biological and Cybersecurity CCLs for Gemini Helium (critical capability threshold risks remain unexcluded, managed only by ongoing mitigations), notes hallucination, jailbreak, timeout, and higher token consumption at high thinking levels, defers sections on architecture, training data, hardware, and acceptable use to the Hydrogen card, and mentions a safety evaluation based on Gemini Argon FSF (April 2026).

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Helium-Model-Card.pdf)
