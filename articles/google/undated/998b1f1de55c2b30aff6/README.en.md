# Gemini 2.5 Computer Use Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/b3f56bc303fcffdc7eb76903843f273565a8eb3a686686cd55195fa2816cc39d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 7 October 2025

The report describes the Gemini 2.5 Computer Use model, built on Gemini 2.5 Pro (06-2025) with post-training to improve UI control, primarily optimized for browser interaction. The model takes text prompts, screenshots, and prior actions as input and outputs UI actions (e.g., clicks, typing) as function calls. Benchmarks include Online Mind2Web (69.0% official, 65.7% by Browserbase), WebVoyager (88.9% official, 79.9% by Browserbase), Android World (69.7% by Google DeepMind), and OSWorld, outperforming the compared Claude Sonnet 4.5/4 and OpenAI's Computer Using Agent Model. The report covers three risk categories (prompt injection and adversarial misuse, benign-use mistakes, and sensitive/harmful content) plus mitigations such as confirmation requests for high-risk actions, runtime safety filtering, and blocking of illegal or dangerous sites.

## Practical use

Useful for understanding the model's capability boundaries, benchmark numbers and comparisons, and product-grade safeguards like user confirmation for high-risk operations, informing evaluation or integration of computer-use agents.

## Evidence and limitations

Some benchmark scores are self-reported, and computer-use evaluation is sensitive to environment and system instructions; OS control was not yet supported and OSWorld has no self-reported score. The model inherits hallucination, causal understanding, and complex reasoning limitations of the base model with a January 2025 knowledge cutoff; the report is dated October 7, 2025 and reflects only that point in time.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf)
