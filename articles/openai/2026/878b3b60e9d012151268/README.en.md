# How Descript engineers multilingual video dubbing at scale

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

Descript redesigned its translation and dubbing pipeline around OpenAI's GPT-5 reasoning models: transcription text is split into chunks at sentence boundaries and pauses, syllable counts per chunk are computed and converted into target syllable budgets using per-language speaking rates, and generation optimizes duration matching and semantic fidelity jointly, using neighboring chunks as context for coherence. In the 30 days after launch, exports of dubbed translated videos grew 15%, duration adherence improved by 13 to 43 percentage points, the share of segments meeting the target rose from 40%–60% to 73%–83%, and 85.5% of segments scored 4–5 on semantics.

## Practical use

Shows how enterprise video localization can treat speaking-rate duration as a first-class constraint in LLM translation, with listening tests defining natural-rate ranges and automated metrics to keep evaluating model versions and prompt variants; the chunking and syllable-budget design is directly reusable.

## Evidence and limitations

Results are self-reported by Descript, with duration and semantic metrics relying on its own evaluation (including LLM-as-judge) and listening-test thresholds (slowing up to 10%, speeding up to 20% counts as natural); dubbing accepts a lower semantic threshold, results vary notably by language, and long-term effects are undisclosed.

[Source](https://openai.com/index/descript)
