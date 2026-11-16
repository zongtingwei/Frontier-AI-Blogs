# Introducing Computer Use in Gemini 3.5 Flash

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-24

The blog announces that computer use, previously a standalone Gemini 2.5 model, is now a built-in tool in Gemini 3.5 Flash, letting developers build agents that see, reason, and act across browser, mobile, and desktop environments for long-horizon enterprise automation such as continuous software testing. Mitigations include targeted adversarial training against prompt injection and two optional enterprise safeguards: requiring user confirmation for sensitive/irreversible actions, and auto-stopping tasks when indirect prompt injection is detected. It was available via the Gemini API and Gemini Enterprise Agent Platform, with a Browserbase demo and a reference implementation.

## Practical use

Gives developers building browser/desktop automation agents concrete API entry points, safety best-practice documentation, and open-source reference implementation links.

## Evidence and limitations

The post provides no specific OSWorld or other benchmark scores; safeguards are vendor-supplied mitigations, and Google still recommends combining them with sandboxing, human-in-the-loop verification, and access controls.

[Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3-5-flash)
