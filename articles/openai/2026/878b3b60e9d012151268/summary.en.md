---
article_id: 878b3b60e9d012151268
source_content_hash: 61026607dbfa4736259d61ec6438675c989aec4b44f62ff902ca9c7d3bbc4056
source_summary_hash: d867c068757854fb5481b543a5270718c1240adeedd891d65e35803eaed0e074
generated_at: '2026-12-31T05:27:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: duration adherence improved by 13 to 43 percentage points
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:54+00:00'
  input_hash: 91c6058946c543104a27064bef051dc4b8a80ea76cd0be8c865a4fc5ea569ebf
---

# How Descript engineers multilingual video dubbing at scale

Descript redesigned its translation and dubbing pipeline around OpenAI's GPT-5 reasoning models: transcription text is split into chunks at sentence boundaries and pauses, syllable counts per chunk are computed and converted into target syllable budgets using per-language speaking rates, and generation optimizes duration matching and semantic fidelity jointly, using neighboring chunks as context for coherence. In the 30 days after launch, exports of dubbed translated videos grew 15%, duration adherence improved by 13 to 43 percentage points, the share of segments meeting the target rose from 40%–60% to 73%–83%, and 85.5% of segments scored 4–5 on semantics.

## Practical use

Shows how enterprise video localization can treat speaking-rate duration as a first-class constraint in LLM translation, with listening tests defining natural-rate ranges and automated metrics to keep evaluating model versions and prompt variants; the chunking and syllable-budget design is directly reusable.

## Evidence and limitations

Results are self-reported by Descript, with duration and semantic metrics relying on its own evaluation (including LLM-as-judge) and listening-test thresholds (slowing up to 10%, speeding up to 20% counts as natural); dubbing accepts a lower semantic threshold, results vary notably by language, and long-term effects are undisclosed.

[Source](https://openai.com/index/descript)
