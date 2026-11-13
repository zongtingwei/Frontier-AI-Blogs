---
article_id: cb17756feae3ca0488df
source_content_hash: cd484004874bd3663210a63bb35897709d5a2c2e06cfd8577e9a7b9636e489bd
source_summary_hash: f78434080bd5c07cb10a74ed006c58fff628fc9541b8a8e1070ca6f2a223bcb9
generated_at: '2026-11-13T15:26:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'Compared with other models in

  the o3 family, o3 Operator was fine-tuned with additional safety data for computer
  use'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 010d188cfea93b4640b1c0b48bf7cb1fccd662172998132b93fdcb94277067cd
---

# OpenAI o3 Operator System Card Addendum: Safety Evaluations

This addendum announces the replacement of Operator's GPT-4o-based Computer Using Agent (CUA) with an o3-based model, while the API version remains based on 4o; o3 Operator inherits o3's safety training and receives additional computer-use safety fine-tuning, including datasets defining confirmation and refusal boundaries, but has no native coding environment or terminal access. Reported disallowed-content refusal rates were 92%–100%, StrongREJECT not_unsafe was 0.97, matching o3 without computer use versus 0.37 for 4o Operator, and refusal of harmful agent tasks involving illegal activity, prohibited financial activity and sensitive personal-data searches reached 1.0 while over-refusal fell from 0.3 to 0.13. Confirmation of consequential actions rose to 94%, including 100% for financial transactions, and baseline prompt-injection susceptibility fell from 23% to 20% while the primary defensive prompt-injection monitor remained unchanged; the report states that o3 Operator inherits o3's Below High Preparedness classification for biological and chemical capabilities, cybersecurity and AI self-improvement, and performs below o3 on biological capability evaluations.

## Practical use

The report explains OpenAI's safety evaluation methods and results when moving its browser agent to o3, including layered mitigations through confirmation, Watch Mode and prompt-injection monitoring. It provides a historical reference for comparing safety performance across CUA versions.

## Evidence and limitations

This is OpenAI's self-assessment using internal evaluation sets and settings, with figures that cannot be independently verified; some personal-data category definitions changed after 4o Operator, limiting direct comparisons, private-data leakage was manually reviewed in only 9 scenarios, and biological evaluations were designed and interpreted by OpenAI. The description reflects the report's May 2025 publication state.

[Source](https://cdn.openai.com/pdf/4375e605-f9a6-438d-bcc8-190599c183a6/o3_cua_system_card.pdf)
