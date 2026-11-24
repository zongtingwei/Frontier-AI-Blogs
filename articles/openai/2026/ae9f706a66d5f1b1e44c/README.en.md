# Prompting GPT-Live for languages and regional accents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

The post explains how to select voices and conversation instructions for GPT-Live voice applications covering languages and regional accents such as Indian English, Central/Northern Peninsular Castilian Spanish, and Dubai Arabic. It covers the built-in voice list (including Bossa, Nira, and others), how to write descriptions and script_hint examples for prompt-to-voice speech generation, and consent requirements for creating custom voices from recordings. Testing recommendations include pronunciation of place names and proper nouns, Indian lakh/crore number conventions, booking code corrections, and edge cases like mid-conversation language switching.

## Practical use

Provides directly reusable conversation instruction templates (a Spanish shopping assistant, an Arabic-English bilingual strategy, a Hindi honorifics example) plus a reusable voice QA checklist covering pronunciation, number conventions, identifier read-back, and language switching.

## Evidence and limitations

Accents are guided by voice descriptions and session prompts, so there is no guarantee every reply retains the target accent; bidirectional switching should be tested, including after session reconnects. Voice descriptions target specific regional variants (e.g., Peninsular Castilian's s/z distinction) and do not apply to all Spanish-speaking regions; recorded custom voices require explicit consent, and voice creation is not available on Zero Data Retention.

[Source](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
