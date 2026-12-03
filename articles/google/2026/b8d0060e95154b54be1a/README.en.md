# Gemini 4 Audio (Live, Live Translate) Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/62974d609d4499101453ebda3759e4063db753b842b57dea209587ffd86743f5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-02

This is the model card for Gemini 4 Audio (Live and Live Translate), released December 2026. Gemini 4 Live targets scale and cost efficiency, combining conversational intelligence, fluent dialogue, and visual grounding; Gemini 4 Live Translate provides real-time speech-to-speech translation in over 70 languages. The models are primarily based on Gemini 3 Pro with extended capabilities from Gemini 4 Hydrogen; both support a 128K-token context window and 64K-token output, with Live accepting audio, image, video, and text input and Live Translate accepting audio only. The card gives no specific benchmark numbers, only noting evaluations via automated and human evaluation, expert human review, child safety assessment, and red-teaming, citing Google's AI Principles and Generative AI policy. Frontier safety assessments, based on Gemini 3.7 Flash and Gemini 4 Hydrogen results, conclude Gemini 4 Audio is unlikely to reach any Tracked or Critical Capability Levels (T/CCLs). Known limitations include base-model issues (e.g., hallucination), still-improving jailbreak resistance, occasional latency or timeouts, higher token consumption in extended-capability versions, and a January 2025 knowledge cutoff.

## Practical use

Useful for understanding the positioning of the two variants, input/output specs, distribution channels (Google Antigravity, Gemini API, Gemini App, Google AI Studio, Google Search Live, plus Google Translate and Google Meet for Live Translate), safety evaluation methods, and known limitations, informing use or integration decisions.

## Evidence and limitations

The report omits training data details, hardware/software information, and specific benchmarks and numerical results, which require consulting the Gemini 3 Pro and Gemini 4 Hydrogen documentation and their respective Evals & Methodology documents. The frontier safety conclusion is inferred from evaluations of related models rather than direct testing of this model, and the card may be revised with updates.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Audio-Model-Card.pdf)
