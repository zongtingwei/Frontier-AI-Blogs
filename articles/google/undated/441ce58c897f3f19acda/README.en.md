# Gemini 4 Hydrogen Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/08fb5c681301f8b2e45ee468ca059c28bc0262cdc102cc8a072a1c93fd1e2a03.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 12 November 2026

The model card describes Gemini 4 Hydrogen, a fast execution model adapted from Gemini 4 Carbon, positioned for everyday coding and agentic workflows, complementing the frontier Gemini 4 Carbon and Argon models built for deep long-horizon reasoning. It has a unified 1M-token input/output context window, 64K default synchronous output extendable to 1M via background long decoding, supports text, image, audio, and video inputs, offers four thinking levels, and was released in November 2026 (knowledge cutoff March 2026) via the Gemini app, Gemini API, Google AI Studio, Google Sheets, and other channels. Internal automated safety evaluations versus Gemini 3.8 Flash show a 7.00 percentage-point improvement in multimodal (image-to-text) safety and 1.10 points in multilingual safety, but a 5.57-point increase in unjustified refusals, especially in multimodal scenarios; Frontier Safety evaluations found no substantive capability gain over Gemini 4 Argon, so no full critical-capability evaluation was done, while targeted CBRN (bioinformatics) and cybersecurity assessments concluded neither reached CCL but both touched CCL alert thresholds, requiring continued deployment mitigations.

## Practical use

Useful for quickly understanding the model's positioning, context/output specs, distribution channels, four thinking levels, and the specific safety-evaluation numbers and CBRN/cybersecurity Frontier Safety conclusions, which directly inform deployment-risk assessment and comparison against Gemini 3.8 Flash and 4 Argon safety baselines.

## Evidence and limitations

The report contains no concrete benchmark scores, detailed results require the external evaluation methods page, and all safety evaluations are automated rather than human or red-team testing; safety results are not directly comparable to earlier model cards due to methodology updates, training data/architecture/hardware details are referenced from the Gemini 4 Carbon model card, and the card reflects the model's November 2026 release state and may be revised.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf)
