---
article_id: 54039a329c2b1e97833a
source_content_hash: 7a63ff117fff2674bf14498b005a4935e1164590618efe04023ca97f40c82392
source_summary_hash: 3a306083eab32ff999f4c6805c8e84a97f09a224ae0420524d302ab30cf23420
generated_at: '2026-11-13T10:56:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Zendesk is currently piloting the new agentic AI platform with early
  adopter customers.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: 17ea1f4d108a1a4e1cf1ec0d3a1a8fda03ab1aa624de0a21d7f0dd38336b285c
---

# Zendesk uses OpenAI to build adaptive service agents focused on resolutions

The article describes Zendesk's then-piloting customer service agents, which assign task identification, multi-turn RAG, process compilation, and execution to different agents, with natural-language business rules constraining actions. The company claims this setup shortens configuration time from days to minutes, and combines offline evaluation with online resolution rate, edit rate, and latency when choosing models. The platform targets an 80% automation rate, but broader pilot metrics have not yet been published.

## Practical use

It offers an architectural reference for customer service systems moving from intent classification toward multi-turn reasoning with controlled execution, and shows how model selection, launch previews, and continuous evaluation can be combined.

## Evidence and limitations

The efficiency improvements are company-reported, and the 80% figure is a goal rather than a validated general outcome; pilot scale and evaluation methods are not detailed, and displayed chains of thought alone do not prove that decision explanations are faithful or reliable.

[Source](https://openai.com/index/zendesk)
