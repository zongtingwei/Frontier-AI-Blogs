---
article_id: ae9f706a66d5f1b1e44c
source_content_hash: 2efe521964cddc64655509a72907524737d379cf3b3d1b2bca26143764d93eb6
source_summary_hash: 49bd393c6cb476ec1f85d44ecf7ad620b9f770db313679578375e737e9ad4e41
generated_at: '2026-11-20T00:37:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: While the default options for GPT-Live can go a long way, there are
  additional considerations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-20T00:38:14+00:00'
  input_hash: d3283d730e043f60d85861e99a3fdc21fb1bb0ae9e4a1f4a37a7afe90c773658
---

# Prompting GPT-Live for languages and regional accents

The blog explains how to build GPT-Live voice agents across languages and regional accents: choose a voice from the built-in library (e.g., Brazilian Portuguese Bossa/Tempo, Hindi Nira), generate a synthetic voice from a text description via prompt-to-voice, or create a custom voice from consented recordings for eligible customers. It gives three examples with accompanying session instructions—Hindi-influenced English, central/northern Castilian Spanish, and urban Dubai Arabic—and recommends testing what the app actually says, including proper noun pronunciation, Indian lakh/crore number reading, numbered-item corrections, and mixed-language conversation.

## Practical use

Gives engineers building multilingual or regional-accent voice agents actionable configuration steps: voice selection and generation parameters, script_hint usage, monolingual and multilingual session prompt templates, and a concrete test checklist covering pronunciation, number conventions, correction flows, and language switching.

## Evidence and limitations

The voice descriptions and session prompts only steer the accent and do not guarantee every reply keeps it, so testing must be two-way, including after session reconnection. Regional voice descriptions target specific variants (e.g., Peninsular Spanish s/z distinction) and are not universally applicable; voice creation is not available with Zero Data Retention, recorded voices require explicit speaker consent and usage rights, and listeners must be told the voice is AI-generated.

[Source](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
