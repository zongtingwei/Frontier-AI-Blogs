# Prompting GPT-Live for languages and regional accents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-19

The blog explains how to select and design voices for GPT-Live voice apps across languages and regions: test built-in voices (e.g., Hindi Nira, Brazilian Portuguese Bossa/Tempo, Spain Spanish Senda/Lino), generate synthetic voices from text descriptions via prompt-to-voice, or create custom voices from consenting speakers. It gives three examples—Indian English, central/northern Castilian Spanish, and Emirati Arabic for Dubai—plus session instruction templates covering language-switching strategies, honorific phrasing examples, and voice design scripts.

## Practical use

Readers can directly apply the voice-selection workflow, prompt-to-voice description templates, script_hint examples, and session instructions to build voice agents tailored to regional audiences, including local number conventions (e.g., lakh/crore) and register, and use the edge-case checklist for pronunciation, numbering, and mixed-language behavior.

## Evidence and limitations

Voice descriptions and session prompts can steer an accent but don't guarantee every reply keeps it, so language switching needs testing in both directions (including after session reconnects), and some accent descriptions aren't universally applicable across regions. Recorded voice creation requires explicit speaker consent and rights and isn't supported in Zero Data Retention scenarios; the built-in voice catalog should be checked against official documentation.

[Source](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
