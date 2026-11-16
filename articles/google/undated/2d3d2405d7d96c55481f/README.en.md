# Gemini 3.7 Flash Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/6d7f1347e7f55d44a634bef40bd96fd3e70d331826382c75733b633af3be9aef.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 13 August 2026

This is the official model card for Gemini 3.7 Flash, released in August 2026. The model is an iteration of the Gemini 3 family built on Gemini 3.6 Flash, with core improvements in reasoning algorithms and support for agentic video understanding, plus customizable thinking configurations to trade off quality, cost, and latency. It accepts text, image, audio, and video input with a 1M token context window and 64K text output, is distributed via the Gemini App, Gemini API, and Google AI Studio, and was evaluated on reasoning, coding, agentic tool use, multimodal, multilingual, and long-context benchmarks. Automated safety evaluations relative to Gemini 3.6 Flash showed text-to-text safety +1.17pp (lower is better), multilingual safety -0.48pp, tone -0.47pp (higher is better), and unwarranted refusals +0.84pp (lower is better); human red-teaming confirmed child safety met release thresholds, with safety similar to or better than Gemini 3.6 Flash. Under the April 2026 Frontier Safety Framework, the model reached no tracked or critical capability levels, though the CBRN Uplift Level 1 CCL and cybersecurity CCL hit alert thresholds. Known limitations include hallucinations, a knowledge cutoff of March 2026 (January 2025 for some domains), and occasional slow responses or timeouts.

## Practical use

Provides official specifications, distribution channels, benchmark coverage, specific automated safety evaluation numbers, and Frontier Safety Framework conclusions across CBRN, cybersecurity, harmful manipulation, and ML R&D, serving as an official reference for model selection and understanding its safety boundaries.

## Evidence and limitations

Training data, architecture, and hardware details defer to the Gemini 3.6 Flash model card without specifics; the page 5 benchmark table values are not included in the text. Safety results are automated rather than human or red-team evaluations, are not directly comparable to earlier model cards due to evaluation-set updates, and red-teaming only compared against Gemini 3.1 Pro; the knowledge cutoff limits awareness of later events.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-7-Flash-Model-Card.pdf)
