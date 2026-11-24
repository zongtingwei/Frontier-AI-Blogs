---
article_id: ae9f706a66d5f1b1e44c
source_content_hash: ebd0425a66d86a40341ba9e6c42409033b713d201ca38dec216824740af7f3b6
source_summary_hash: de9f346277ae971377c02b0a7051b451bc258c824e522bef8653b0caba8b656a
generated_at: '2026-11-24T06:04:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: using regional varieties such as Indian English, Spanish from Spain,
  and Emirati Arabic
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:36+00:00'
  input_hash: b2e1dbdc840427d9da9692ef97750c422787432467bf3ac4786bfda050abde3c
---

# Prompting GPT-Live for languages and regional accents

The post explains how to select voices and conversation instructions for GPT-Live voice applications covering languages and regional accents such as Indian English, Central/Northern Peninsular Castilian Spanish, and Dubai Arabic. It covers the built-in voice list (including Bossa, Nira, and others), how to write descriptions and script_hint examples for prompt-to-voice speech generation, and consent requirements for creating custom voices from recordings. Testing recommendations include pronunciation of place names and proper nouns, Indian lakh/crore number conventions, booking code corrections, and edge cases like mid-conversation language switching.

## Practical use

Provides directly reusable conversation instruction templates (a Spanish shopping assistant, an Arabic-English bilingual strategy, a Hindi honorifics example) plus a reusable voice QA checklist covering pronunciation, number conventions, identifier read-back, and language switching.

## Evidence and limitations

Accents are guided by voice descriptions and session prompts, so there is no guarantee every reply retains the target accent; bidirectional switching should be tested, including after session reconnects. Voice descriptions target specific regional variants (e.g., Peninsular Castilian's s/z distinction) and do not apply to all Spanish-speaking regions; recorded custom voices require explicit consent, and voice creation is not available on Zero Data Retention.

[Source](https://developers.openai.com/blog/prompting-multilingual-voice-agents)
