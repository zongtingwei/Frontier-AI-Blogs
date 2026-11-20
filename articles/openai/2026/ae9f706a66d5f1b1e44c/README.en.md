# Prompting GPT-Live for languages and regional accents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

The blog explains how to build GPT-Live voice agents across languages and regional accents: choose a voice from the built-in library (e.g., Brazilian Portuguese Bossa/Tempo, Hindi Nira), generate a synthetic voice from a text description via prompt-to-voice, or create a custom voice from consented recordings for eligible customers. It gives three examples with accompanying session instructions—Hindi-influenced English, central/northern Castilian Spanish, and urban Dubai Arabic—and recommends testing what the app actually says, including proper noun pronunciation, Indian lakh/crore number reading, numbered-item corrections, and mixed-language conversation.

## Practical use

Gives engineers building multilingual or regional-accent voice agents actionable configuration steps: voice selection and generation parameters, script_hint usage, monolingual and multilingual session prompt templates, and a concrete test checklist covering pronunciation, number conventions, correction flows, and language switching.

## Evidence and limitations

The voice descriptions and session prompts only steer the accent and do not guarantee every reply keeps it, so testing must be two-way, including after session reconnection. Regional voice descriptions target specific variants (e.g., Peninsular Spanish s/z distinction) and are not universally applicable; voice creation is not available with Zero Data Retention, recorded voices require explicit speaker consent and usage rights, and listeners must be told the voice is AI-generated.

[Source](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
