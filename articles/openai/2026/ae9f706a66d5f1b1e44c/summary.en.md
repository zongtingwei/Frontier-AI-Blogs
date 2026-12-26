---
article_id: ae9f706a66d5f1b1e44c
source_content_hash: 037cd2865c67c1db2665fe5ddeb8ac2e5d4f385b3960be9ba8d67256ab9ea4d4
source_summary_hash: 9f5592be547aa33623ed187f0a5697aa88139879cc34e11a3c022b1144a16262
generated_at: '2026-12-26T04:33:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: While voice descriptions and session prompts can steer an accent, they
  don't
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-26T04:34:32+00:00'
  input_hash: 954a2da6333ee3250f5144dc50bad88675f8087c9ff044bc0792273c5d7df8ff
---

# Prompting GPT-Live for languages and regional accents

The blog explains how to select and design voices for GPT-Live voice apps across languages and regions: test built-in voices (e.g., Hindi Nira, Brazilian Portuguese Bossa/Tempo, Spain Spanish Senda/Lino), generate synthetic voices from text descriptions via prompt-to-voice, or create custom voices from consenting speakers. It gives three examples—Indian English, central/northern Castilian Spanish, and Emirati Arabic for Dubai—plus session instruction templates covering language-switching strategies, honorific phrasing examples, and voice design scripts.

## Practical use

Readers can directly apply the voice-selection workflow, prompt-to-voice description templates, script_hint examples, and session instructions to build voice agents tailored to regional audiences, including local number conventions (e.g., lakh/crore) and register, and use the edge-case checklist for pronunciation, numbering, and mixed-language behavior.

## Evidence and limitations

Voice descriptions and session prompts can steer an accent but don't guarantee every reply keeps it, so language switching needs testing in both directions (including after session reconnects), and some accent descriptions aren't universally applicable across regions. Recorded voice creation requires explicit speaker consent and rights and isn't supported in Zero Data Retention scenarios; the built-in voice catalog should be checked against official documentation.

[Source](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
