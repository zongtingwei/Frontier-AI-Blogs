# OpenAI o3 Operator System Card Addendum: Safety Evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/84bbf0059b00461bcace9e859c138162ae15094cb309bdefaaa7183b55cbd4fa.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-23

This addendum announces the replacement of Operator's GPT-4o-based Computer Using Agent (CUA) with an o3-based model, while the API version remains based on 4o; o3 Operator inherits o3's safety training and receives additional computer-use safety fine-tuning, including datasets defining confirmation and refusal boundaries, but has no native coding environment or terminal access. Reported disallowed-content refusal rates were 92%–100%, StrongREJECT not_unsafe was 0.97, matching o3 without computer use versus 0.37 for 4o Operator, and refusal of harmful agent tasks involving illegal activity, prohibited financial activity and sensitive personal-data searches reached 1.0 while over-refusal fell from 0.3 to 0.13. Confirmation of consequential actions rose to 94%, including 100% for financial transactions, and baseline prompt-injection susceptibility fell from 23% to 20% while the primary defensive prompt-injection monitor remained unchanged; the report states that o3 Operator inherits o3's Below High Preparedness classification for biological and chemical capabilities, cybersecurity and AI self-improvement, and performs below o3 on biological capability evaluations.

## Practical use

The report explains OpenAI's safety evaluation methods and results when moving its browser agent to o3, including layered mitigations through confirmation, Watch Mode and prompt-injection monitoring. It provides a historical reference for comparing safety performance across CUA versions.

## Evidence and limitations

This is OpenAI's self-assessment using internal evaluation sets and settings, with figures that cannot be independently verified; some personal-data category definitions changed after 4o Operator, limiting direct comparisons, private-data leakage was manually reviewed in only 9 scenarios, and biological evaluations were designed and interpreted by OpenAI. The description reflects the report's May 2025 publication state.

[Source](https://cdn.openai.com/pdf/4375e605-f9a6-438d-bcc8-190599c183a6/o3_cua_system_card.pdf)
