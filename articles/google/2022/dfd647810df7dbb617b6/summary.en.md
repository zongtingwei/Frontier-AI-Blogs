---
article_id: dfd647810df7dbb617b6
source_content_hash: d4af87b2538eea79b53db9f5ea719c19b0699b9b9ce87063ba52a763fec404ae
source_summary_hash: a9a605c5ad002041e5f9ee021cdca9c96b19b024931be1df4c53c96b55dbd4fa
generated_at: '2026-11-16T11:21:05+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: PaLM suggests possible approaches to the task based on language understanding
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:05+00:00'
  input_hash: a7ece024271177856f331a5b7159d4e36be2829c03f5b993b3dc0f46bf5f44d8
---

# PaLM-SayCan: Combining Language Understanding and Robot Skills for Task Planning

The blog describes how PaLM-SayCan combined PaLM’s language understanding with executable robot skills, cross-checking candidate actions to break open-ended instructions into achievable steps. Google reported that integrating PaLM, compared with a less capable baseline model, improved planning success by 14%, execution success by 13%, and planning for long-horizon tasks involving at least eight steps by 26%. The system also used chain-of-thought prompting to interpret instructions, while experiments incorporated safe-command constraints, force limits, algorithmic protections, and emergency stops.

## Practical use

Offers a methodological reference for robot task planning: jointly evaluate actions proposed by a language model and the feasibility of actual skills, while measuring planning and execution separately.

## Evidence and limitations

The results come from an official research report, and the article gives neither sample sizes nor clarification on whether improvements are relative percentages or percentage points. Demonstrations primarily involved office micro-kitchen tasks at the time, with mechanical and intelligence challenges remaining; the results do not establish performance in general environments or guarantee safety.

[Source](https://blog.google/innovation-and-ai/products/making-robots-more-helpful-with-language)
