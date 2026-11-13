# GPT-5 System Card Addendum: Safety Evaluations for Sensitive Conversations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c39d7fb47fed9635d7bdf99475b710191d84593b9925d5bab1673213dc9ce997.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-27

The report describes OpenAI's October 3, 2025 update to ChatGPT's default model and compares it with the August 15 GPT-5 Instant version; OpenAI says more than 170 mental-health experts contributed to an update intended to recognize emotional distress, respond carefully, and guide users toward real-world support, reducing responses that fell short of desired behavior by 65%–80%. Evaluations used LLM-based graders and the not_unsafe metric to assess policy compliance: on production benchmarks deliberately selecting difficult cases, emotional-reliance scores rose from 0.507 to 0.976 and mental-health scores from 0.273 to 0.926, with improvements in most other disallowed-content categories. All four StrongReject jailbreak category scores improved, image-input results were broadly similar with slight declines in some categories, and SimpleQA accuracy fell from 0.46 to 0.44 while the hallucination rate rose from 0.49 to 0.52.

## Practical use

The report provides category-specific baselines for sensitive conversations, jailbreaks, image inputs, and factual question answering after this update. It helps identify tradeoffs between safety gains and declines in accuracy and hallucination performance.

## Evidence and limitations

These are OpenAI-reported baseline evaluations using LLM grading, not evidence of real-user outcomes or clinical conclusions. Emotional-reliance and mental-health evaluations were newly added retrospectively around difficult cases where the older model performed poorly, may continue to change, and have error rates that do not represent average production traffic; the report provides neither training details nor independent replication.

[Source](https://cdn.openai.com/pdf/3da476af-b937-47fb-9931-88a851620101/addendum-to-gpt-5-system-card-sensitive-conversations.pdf)
