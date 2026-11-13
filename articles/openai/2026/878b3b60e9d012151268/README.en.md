# How Descript engineers multilingual video dubbing at scale

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

Descript rebuilt its translation dubbing pipeline with OpenAI reasoning models: chunking at sentence boundaries and pauses, optimizing for both semantics and duration using syllable counts, per-language speech-rate assumptions, and neighboring context. Company-reported results: segments fitting acceptable pacing windows rose from 40–60% to 73–83%, gains of 13–43 points across languages, and dubbed video exports grew 15% in the first 30 days after launch. In independent model scoring, 85.5% of segments received four or five on semantic fidelity.

## Practical use

Shows how to front-load duration constraints into text generation for video localization, and how to continuously compare models and prompts with listening tests plus automated semantic scoring.

## Evidence and limitations

Results come from internal company evaluations with language-dependent performance, and semantic scores are model-judged. Dubbing uses a looser semantic threshold than pure subtitling, and export growth alone doesn't prove quality improvements caused it.

[Source](https://openai.com/index/descript)
