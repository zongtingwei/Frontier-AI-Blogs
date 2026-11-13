---
article_id: 878b3b60e9d012151268
source_content_hash: c2cdeb006ba1482516e2fb88157190033359fcf6876642246dbef3bbf7cf5403
source_summary_hash: 817337f43cbb7c4fb9c265d745d9a9c4c49ad776c84c25f2712ba79e6f4f5d13
generated_at: '2026-11-13T10:48:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The prompt asks the model to optimize for both duration adherence and
  meaning preservation.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:09+00:00'
  input_hash: e49b471aa05eb56a264b889ab1570059afc5527abbf9bbbdfb6b8dd1d601aa60
---

# How Descript engineers multilingual video dubbing at scale

Descript rebuilt its translation dubbing pipeline with OpenAI reasoning models: chunking at sentence boundaries and pauses, optimizing for both semantics and duration using syllable counts, per-language speech-rate assumptions, and neighboring context. Company-reported results: segments fitting acceptable pacing windows rose from 40–60% to 73–83%, gains of 13–43 points across languages, and dubbed video exports grew 15% in the first 30 days after launch. In independent model scoring, 85.5% of segments received four or five on semantic fidelity.

## Practical use

Shows how to front-load duration constraints into text generation for video localization, and how to continuously compare models and prompts with listening tests plus automated semantic scoring.

## Evidence and limitations

Results come from internal company evaluations with language-dependent performance, and semantic scores are model-judged. Dubbing uses a looser semantic threshold than pure subtitling, and export growth alone doesn't prove quality improvements caused it.

[Source](https://openai.com/index/descript)
